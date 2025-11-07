from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.interview_questions_helper import interview_questions_helper
from helper.doc_converter_helper import doc_converter
from database.cosmos_db import cosmos_db_jd 
from helper.api_authentication_helper import token_required


"""
The following class is designed to Interview Questions Preparation guide for candidate.
"""
class interview_questions(Resource):
    """defining the API in post method"""
    @token_required
    def post(self):
        try:
            resume_file = request.files.get('file')
            job_id = request.form.get('job_id')
            form_data = request.form.to_dict()        

            if not resume_file:
                return make_response(jsonify({"error": "Invalid input. 'resume_file' is required."}), 400)		
            else:
                txt_resume = doc_converter(resume_file)

            if not job_id:
                return make_response(jsonify({"error": "Invalid input. 'job_id' is required.","status_code":400}), 400)
            else:
                cosmos_jd = cosmos_db_jd('')
                job_data = cosmos_jd.find_item_in_cosmos(job_id)
            
                
            subject, body, prompt_second, generated_response, prompt_first = interview_questions_helper(txt_resume, job_data, form_data).get_email()
    
            result={"message":"Success","messageList":[],"response":generated_response,"total_count":0,"search_query":"", "prompt":[],"matched_records":0,"status_code":200}
            result["prompt"]= [{"promptsecond":prompt_second, "promptfirst":prompt_first}] 
            result["messageList"] = [{"subject":subject, "body":body}]
            result["total_count"] = len(result["messageList"])
            return make_response(jsonify(result),200)
        
        except Exception as e:
            result={"message":"Failure","messageList":[],"response":"Interview Quetions Cannot Be Generated","total_count":0,"search_query":"", "prompt":[],"matched_records":0,"status_code":500}
            result["prompt"] = "Prompt can't be shared"
            result["messageList"] = [{"subject":{"error" : f"{e}"},"body":{"error" : f"{e}"}}] 
            result["total_count"] = len(result["messageList"])
            return make_response(jsonify(result),500) 