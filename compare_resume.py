from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.compare_resume_helper import compare_resume_helper
from helper.doc_converter_helper import doc_converter
from database.cosmos_db import cosmos_db_jd
from helper.api_authentication_helper import token_required

class compare_resume(Resource):
    @token_required
    def post(self): 
        try:
            files = request.files.getlist('file')
            jd_id, skills, job_primary_skill, job_experience, ed_qualification, certification_and_licenses = (
                request.form.get('job_id'),
                request.form.get('skills'),
                request.form.get('jobPrimarySkill'),
                request.form.get('jobExperience'),
                request.form.get('education'),
                request.form.get('CertificationAndLicenses')
            )
            
            if not files or len(files) > 5:
                response = {"error": "Invalid input. Number of resume files should be less than 5", "status_code": 400}
                return make_response(jsonify(response), 400)
            
            file_list = [doc_converter(file) for file in files]
            
            if not jd_id:
                response = {"error": "Invalid input. 'Job ID' is required.", "status_code": 400}
                return make_response(jsonify(response), 400)
            
            jd_detail = cosmos_db_jd("").find_item_in_cosmos(id=jd_id)
            if not jd_detail:
                response = {"error": "Invalid input. 'Job ID' does not exist", "status_code": 400}
                return make_response(jsonify(response), 400)
            
            job_dec = jd_detail

            if certification_and_licenses == "[]":
                certification_and_licenses = ""
            
            if not all([skills, job_primary_skill, job_experience, ed_qualification]):
                response = {"error": "Invalid input. 'skills', 'Primary Skill', 'job Experience', and 'Education' are required.", "status_code": 400}
                return make_response(jsonify(response), 400)

            params = {
                'file_list': file_list,
                'skills': skills,
                'job_primary_skill': job_primary_skill,
                'job_experience': job_experience,
                'ed_qualification': ed_qualification,
                'certification_and_licenses': certification_and_licenses,
                'job_dec': job_dec
            }
            return jsonify(compare_resume_helper(**params))
        
        except Exception as e:
            response = {"error": str(e), "status_code": 500}
            return make_response(jsonify(response), 500)
