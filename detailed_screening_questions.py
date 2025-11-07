from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.detailed_screening_questions_helper import detailed_screening_questions_helper
from helper.doc_converter_helper import doc_converter
import json
from helper.api_authentication_helper import token_required
"""
The following class is designed to generate detailed screening questions based on the given JD
"""
class detailed_screening_questions(Resource):
    """defining the API in post method"""
    @token_required
    def post(self):
        try:
            try:
                job_id=request.form["job_id"]
            except Exception as e:
                job_id=False
            try:
                domain=request.form["domain"]
            except Exception as e:
                domain=False 
            try:   
                industry=request.form["industry"]
            except Exception as e:
                industry=False
            try:
                taxterms=request.form["taxTerms"]
            except Exception as e:
                taxterms=False
            try:    
                experience=request.form["jobExperience"]
            except Exception as e:
                experience=False
            try:
                skills=request.form["skills"]
            except Exception as e:
                skills=False
            try :
                res_file = request.files['resume']
            except Exception as e:
                res_file=False
            try:
                job_type=request.form["jobType"]
            except Exception as e:
                job_type=False
            try:
                job_title=request.form["jobTitle"]
            except Exception as e:
                job_title=False
            try:
                remote_job=request.form["remoteJob"]
            except Exception as e:
                remote_job=False
            try:
                job_description=request.form["jobDescription"]
            except Exception as e:
                job_description=False
                
            if not (job_id and res_file):
                
                result={"message":"Failure","messageList":[],"response":"Detailed Screening Questions Cannot Be Generated","total_count":0,"search_query":"", "prompt":"","matched_records":0,"status_code":400}
                result["prompt"]="Prompt can't be shared"
                result["messageList"].append({"questions":["Please provide a valid input for job description and resume"]})
                result["total_count"]=len(result["messageList"])
                return make_response(jsonify(result),400)  
            
            txt_resume = doc_converter(res_file)
            job_data={"job_id":job_id,"domain":domain,"industry":industry,"taxTerms":taxterms,"jobExperience":experience,"skills":skills,"jobType":job_type,"jobTitle":job_title,"remoteJob":remote_job,"jobDescription":job_description}
            
            output,prompt=detailed_screening_questions_helper(job_data,txt_resume)
            
            result={"message":"Success","messageList":[],"response":"Generated Detailed Screening Questions","total_count":0,"search_query":"", "prompt":"","matched_records":0,"status_code":200}
            result["prompt"]=prompt
            result["messageList"].append({"questions":output})
            result["total_count"]=len(result["messageList"])

            return make_response(jsonify(result),200)

        except Exception as e:
            result={"message":"Failure","messageList":[{"questions":{"error" : f"{e}"}}],"response":"Detailed Screening Questions Cannot Be Generated","total_count":1,"search_query":"", "prompt":"Prompt can't be shared","matched_records":0,"status_code":500}
            return make_response(jsonify(result),500)