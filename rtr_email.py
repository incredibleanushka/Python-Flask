from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.rtr_email_helper import rtr_email_helper
from database.cosmos_db import cosmos_db_jd
from helper.api_authentication_helper import token_required

"""
The following class is designed to generate an RTR email.
"""
class rtr_email(Resource):
    """defining the API in post method"""
    @token_required
    def post(self):
        try:
            data = request.get_json()

            required_fields = ['job_id','domain', 'jobType', 'jobTitle','requiredHoursPerWeek', 'location','clientName','packageValue']
            missing_fields = [field for field in required_fields if not data.get(field)]

            if missing_fields:
                response = {"error": f"Invalid input. The following fields are missing: {', '.join(missing_fields)}",
                            "status_code": 400}
                return make_response(jsonify(response), 400)
            
            subject, body, generated_text, prompt =  rtr_email_helper(data).get_email()
            response = {
                    "message": "Success",
                    "messageList": [{"subject": subject, "body": body}],
                    "response": generated_text,
                    "search_query": "",
                    "prompt": prompt,
                    "status_code":200
            }
            return make_response(jsonify(response), 200)
        except Exception as e:
            response = {
                        "message": "Failure",
                        "messageList":[{"subject":{"error" : f"{e}"},"body":{"error" : f"{e}"}}],
                        "response": "Can't generate response",
                        "search_query": "",
                        "prompt": "Can;t show prompt",
                        "status_code":500
                    }
            return make_response(jsonify(response), 500)