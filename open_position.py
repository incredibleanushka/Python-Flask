from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.open_position_helper import open_position_helper
from database.cosmos_db import cosmos_db_jd
from helper.api_authentication_helper import token_required


"""AN Email should be sent to the candidate to inform them regarding the open job positions."""
class open_position(Resource):
    @token_required
    def post(self):
        try:
            sender_name, sender_designation, sender_phone, sender_email, not_available_link, not_relevant_link=  "", "", "", "","",""
            params = request.json
            not_available_link, not_relevant_link, receiver_name, company_name, domain, sender_name, sender_designation, sender_phone, sender_email = (
                params.get('not_available_link'),
                params.get('not_relevant_link'),
                params.get('receiver_name'),
                params.get('company_name'),
                params.get('domain'),
                params.get('senderName'),
                params.get('senderDesignation'),
                params.get('senderPhone'),
                params.get('senderEmail')
                )
            job_table = []
            for i in range(1, 6):
                title_key = f'job_title_{i}'
                location_key = f'job_location_{i}'
                description_key = f'job_description_{i}'
                
                title = params.get(title_key)
                location = params.get(location_key)
                description = params.get(description_key)
                
                if title:
                    job_table.append({
                        'title': title,
                        'location': location,
                        'description': description,
                        'apply': f'[apply_link{i}]'
                    })

            if not all([receiver_name, company_name, domain, job_table]):
                response = {"error": "Invalid input. 'Receiver name', 'Company name', 'job details', and 'Domain' are required.", "status_code": 400}
                return make_response(jsonify(response), 400)

            params = {
                'not_available_link':not_available_link,
                'not_relevant_link':not_relevant_link,
                'receiver_name': receiver_name,
                'company_name': company_name,
                'domain': domain,
                'job_table': job_table,
                'sender_name': sender_name,
                'sender_designation': sender_designation,
                'sender_phone': sender_phone,
                'sender_email': sender_email
            }
            return make_response(jsonify(open_position_helper(**params)), 200)
        
        except Exception as e:
            response = {"error": str(e), "status_code": 500}
            return make_response(jsonify(response), 500)
