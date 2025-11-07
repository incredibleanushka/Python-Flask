from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.interview_first_email_helper import interview_first_email_helper
from helper.api_authentication_helper import token_required
import json

class interview_first_email(Resource):
    @token_required
    def post(self):
        try:
            sender_name, sender_designation, sender_phone, sender_email, available, not_available = "", "", "", "","",""
            params = request.json
            sender_name, sender_designation, sender_phone, sender_email = (
                params.get('senderName'),
                params.get('senderDesignation'),
                params.get('senderPhone'),
                params.get('senderEmail')
            )

            available, not_available, candidate_name, company_name, jd_id, job_title, client_name, domain, location, assign_type = (
                params.get('available'),
                params.get('not_available'),
                params.get('candidate_name'),
                params.get('company_name'),
                params.get('job_id'),
                params.get('jobTitle'),
                params.get('clientName'),
                params.get('domain'),
                params.get('location'),
                params.get('jobAssignmentType')
            )
            
            location_dict = json.loads(location) if isinstance(location, str) else location

            if not all(location_dict.get(field) for field in ['city', 'state']):
                response = {"error":"Invalid input. 'city' and 'state' are required.", "status_code": 400}
                return make_response(jsonify(response), 400)
            
            interview = []
            for i in range(1, 4):
                interview_date = f'interview_date{i}'
                interview_time = f'interview_time{i}'
                interview_mode = f'interview_mode{i}'
                interview_location = f'interview_location{i}'
                interview_description = f'interview_description{i}'
                slot = f'slot {i}'
                
                interview_date = params.get(interview_date)
                interview_time = params.get(interview_time)
                interview_mode = params.get(interview_mode)
                interview_location = params.get(interview_location)
                interview_description = params.get(interview_description)
                
                if interview_date:
                    interview.append({
                        'interview_date': interview_date,
                        'interview_time': interview_time,
                        'interview_mode': interview_mode,
                        'interview_location': interview_location,
                        'interview_description': interview_description,
                        'slot': slot
                    })
            if not all([candidate_name, company_name, jd_id, job_title, client_name, domain, assign_type, interview]):
                response = {"error": "Invalid input. 'candidate name', 'company_name', 'job id', 'job title', 'client name', 'domain', 'assign type' and 'interview details' are required.", "status_code": 400}
                return make_response(jsonify(response), 400)

            params = {
                'available': available,
                'not_available': not_available,
                'sender_name': sender_name,
                'sender_designation': sender_designation,
                'sender_phone': sender_phone,
                'sender_email': sender_email,
                'candidate_name': candidate_name,
                'company_name': company_name,
                'domain': domain,
                'location': location,
                'assign_type': assign_type,
                'job_title': job_title,
                'interview': interview
            }

            return make_response(jsonify(interview_first_email_helper(**params)), 200)

        except Exception as e:
            response = {"error": str(e), "status_code": 500}
            return make_response(jsonify(response), 500)
