from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.pre_screening_questions_helper import pre_screening_questions_helper
from database.cosmos_db import cosmos_db_jd
from helper.api_authentication_helper import token_required

#Class for defining API to generate pre screening questions based on given JD 
class pre_screening_questions(Resource):
    #post method for accepting json formatted JD and it will provide pre screening questions as an output
    @token_required
    def post(self):
        
        try:
            try:
                job_data=request.get_json()
                job_attributes=["job_id","jobTitle","jobType","requiredHoursPerWeek","jobWorkAuthorization","taxTerms","remoteJob","skills","jobExperience","domain","industry","location","packageType","packageValue","packageCurrency","jobDescription"]
                
                job_attributes_extracted={}
                for attr in job_attributes:
                    if (attr in list(job_data.keys())) and (job_data[attr]):
                        job_attributes_extracted[attr]=job_data[attr]
                
                if "job_id" not in list(job_attributes_extracted.keys()):
                    job_data=False
            except Exception as e:
                job_data=False
            
            if not job_data:
                result={"message":"Failure","messageList":[],"response":"Pre Screening Questions Cannot Be Generated","total_count":0,"search_query":"", "prompt":"","matched_records":0,"status_code":400}
                result["prompt"]="Prompt can't be shared"
                result["messageList"].append({"questions":["Please provide a valid input for job description"]})
                result["total_count"]=len(result["messageList"])
                return make_response(jsonify(result),400)  
            
            output,prompt=pre_screening_questions_helper(job_attributes_extracted)
            output=output.split("\n")
            new_output=[]
            for i in output:
                if i:
                    j=i
                    if i.endswith("(Yes/No)") or i.endswith(" (Yes/No)"):
                        j=i[:-8]
                    new_output.append(j) 
            
            new_output=output
            result={"message":"Success","messageList":[],"response":"Generated Pre Screening Questions","total_count":0,"search_query":"", "prompt":"","matched_records":0,"status_code":200}
            result["prompt"]=prompt
            result["messageList"].append({"questions":new_output})
            result["total_count"]=len(result["messageList"])
            
            return make_response(jsonify(result),200)

        except Exception as e:
            result={"message":"Failure","messageList":[{"questions":{"error" : f"{e}"}}],"response":"Pre Screening Questions Cannot Be Generated","total_count":1,"search_query":"", "prompt":"Prompt can't be shared","matched_records":0, "status_code":500}
            return make_response(jsonify(result),500)