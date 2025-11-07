from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.api_authentication_helper import token_required
import json
from helper.interview_confirmation_client_helper import interview_confirmation_client_helper

class interview_confirmation_client(Resource):
    @token_required
    def post(self):
        try:

            sender_name, sender_designation, sender_phone, sender_email, sender_company = (
                request.json.get('senderName'),
                request.json.get('senderDesignation'),
                request.json.get('senderPhone'),
                request.json.get('senderEmail'),
                request.json.get('senderCompany')
            )

            available, not_available, candidate_name, job_id,job_company = (
                request.json.get('available'),
                request.json.get('notAvailable'),
                request.json.get('candidateName'),
                request.json.get('job_id'),
                request.json.get('jobCompany')

            )
            
            interview = []
            for i in range(1, 4):
                interview_date = f'interview_date{i}'
                interview_time = f'interview_time{i}'
                interview_mode = f'interview_mode{i}'
                interview_location = f'interview_location{i}'
                interview_description = f'interview_description{i}'
                slot = f'slot {i}'
                
                interview_date = request.json.get(interview_date)
                interview_time = request.json.get(interview_time)
                interview_mode = request.json.get(interview_mode)
                interview_location = request.json.get(interview_location)
                interview_description = request.json.get(interview_description)
                
                if interview_date:
                    interview.append({
                        'interview_date': interview_date,
                        'interview_time': interview_time,
                        'interview_mode': interview_mode,
                        'interview_location': interview_location,
                        'interview_description': interview_description,
                        'slot': slot
                    })
                    
            if not all([job_id, interview]):
                result={"message":"Failure","messageList":[],"response":"Interview Confirmation for client mail cannot be generated","total_count":0,"search_query":"", "prompt":"","matched_records":0,"status_code":400}
                result["prompt"]="Prompt can't be shared"
                result["messageList"].append("Invaild job id and interview details")
                result["total_count"]=len(result["messageList"])
                return make_response(jsonify(result),400)

            params = {
                'available': available,
                'not_available': not_available,
                'sender_name': sender_name,
                'sender_designation': sender_designation,
                'sender_phone': sender_phone,
                'sender_email': sender_email,
                'sender_company':sender_company,
                'candidate_name': candidate_name,
                'interview': interview,
                'job_id':job_id,
                'jobCompany':job_company
            }

            return make_response(jsonify(interview_confirmation_client_helper(**params)), 200)

        except Exception as e:
            response = {"error": str(e), "status_code": 500}
            return make_response(jsonify(response), 500)
