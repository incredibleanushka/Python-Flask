from flask import request, jsonify
from flask_restful import Resource
from helper.candidate_onboarding_helper import candidate_onboarding_helper
from database.cosmos_db import cosmos_db_jd
from flask import make_response
import json
from helper.api_authentication_helper import token_required
#API to generate the email which shall be used to send a mail candidate for the onboarding feedback
class candidate_onboarding(Resource):
    @token_required
    def post(self):
        try:

            data = request.get_json()

            required_fields = ['job_id', 'location', 'jobTitle', 'domain', 'jobType', 'clientName', 'industry']
            missing_fields = [field for field in required_fields if not data.get(field)]

            if missing_fields:
                response = {"error": f"Invalid input. The following fields are missing: {', '.join(missing_fields)}",
                            "status_code": 400}
                return make_response(jsonify(response), 400)

            subject,body,questionaire,surveyprompt,mailprompt = candidate_onboarding_helper(data).get_email()  
            response = {
                "message":"Success",
                "messageList" : [{
                "subject":subject,
                "body":body,
                "survey":questionaire,
                }],
                "response":"Candidate Onboarding Email",
                "search_query": None,
                "prompt": [mailprompt,surveyprompt]
                
            }
            return make_response(jsonify(response),200)
        except Exception:
            
            response = {"error": "Internal Server Error",
                        "status_code":500}
            return make_response(jsonify(response),500)