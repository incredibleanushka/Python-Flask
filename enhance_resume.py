from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.enhance_resume_helper import enhance_resume_helper
from helper.doc_converter_helper import doc_converter
from database.cosmos_db import cosmos_db_jd
from helper.api_authentication_helper import token_required

class enhance_resume(Resource):
    @token_required
    def post(self):
        try:
            resume_file = request.files.get('file')
            resume_content = request.form.get('resume_content')
            jd_id, job_title, client_industry, skills = (
                request.form.get('job_id'),
                request.form.get('jobTitle'),
                request.form.get('industry'),
                request.form.get('skills')
            )

            if not any([resume_file, resume_content]):
                response = {"error": "Invalid input. 'file' or 'resume content' is required.", "status_code": 400}
                return make_response(jsonify(response), 400)

            txt_resume = doc_converter(resume_file) if resume_file and resume_file.filename != "" else resume_content

            if not all([jd_id, job_title, client_industry, skills]):
                response = {"error": "Invalid input. 'Job id', 'job title', 'client industry', and 'skill' are required.", "status_code": 400}
                return make_response(jsonify(response), 400)

            jd_detail = cosmos_db_jd("").find_item_in_cosmos(id=jd_id)
            if not jd_detail:
                response = {"error": "Invalid input. 'Job id' does not exist", "status_code": 400}
                return make_response(jsonify(response), 400)

            params = {
                'txt_resume': txt_resume,
                'jd_detail': jd_detail,
                'job_title': job_title,
                'client_industry': client_industry,
                'skills': skills
            }
            return jsonify(enhance_resume_helper(**params))

        except Exception as e:
            response = {"error": str(e), "status_code": 500}
            return make_response(jsonify(response), 500)
