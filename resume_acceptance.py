from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.doc_converter_helper import doc_converter
from helper.resume_acceptance_helper import resume_acceptance_helper
from database.cosmos_db import cosmos_db_jd
from helper.api_authentication_helper import token_required
import json

class resume_acceptance(Resource):
    @token_required
    def post(self):
        try:
            sender_name, sender_designation, sender_phone, sender_email = "", "", "", ""

            resume_file = request.files.get('file')
            resume_content = request.form.get('resume_content')

            sender_name, sender_designation, sender_phone, sender_email = (
                request.form.get('senderName'),
                request.form.get('senderDesignation'),
                request.form.get('senderPhone'),
                request.form.get('senderEmail')
            )

            jd_id, job_title, client_industry, skills, location, assign_type = (
                request.form.get('job_id'),
                request.form.get('jobTitle'),
                request.form.get('industry'),
                request.form.get('skills'),
                request.form.get('location'),
                request.form.get('jobAssignmentType')
            )
            location_dict = json.loads(location)

            if not all(location_dict.get(field) for field in ['city', 'state', 'country']):
                response = {"error":"Invalid input. 'city', 'state', and 'country' are required.", "status_code": 400}
                return make_response(jsonify(response), 400)
            
            if not all([jd_id, job_title, client_industry, skills, assign_type]):
                response = {"error": "Invalid input. 'job id', 'job title', 'client industry', 'skills', and 'assign type' are required.", "status_code": 400}
                return make_response(jsonify(response), 400)

            if not any([resume_file, resume_content]):
                response = {"error": "Invalid input. Number of resume files should be less than 5, and 'file' or 'resume content' is required.", "status_code": 400}
                return make_response(jsonify(response), 400)

            txt_resume = doc_converter(resume_file) if resume_file else resume_content

            jd_detail = cosmos_db_jd("").find_item_in_cosmos(id=jd_id)
            if not jd_detail:
                response = {"error": "Invalid input. 'Job id' does not exist", "status_code": 400}
                return make_response(jsonify(response), 400)

            job_dec = jd_detail

            params = {
                'txt_resume': txt_resume,
                'sender_name': sender_name,
                'sender_designation': sender_designation,
                'sender_phone': sender_phone,
                'sender_email': sender_email,
                'job_dec': job_dec,
                'client_industry': client_industry,
                'skills': skills,
                'location': location,
                'assign_type': assign_type,
                'job_title': job_title
            }

            return jsonify(resume_acceptance_helper(**params))

        except Exception as e:
            response = {"error": str(e), "status_code": 500}
            return make_response(jsonify(response), 500)
