from flask import request, jsonify,make_response
from flask_restful import Resource
from helper.candidate_referral_helper import candidate_referral_helper
from helper.api_authentication_helper import token_required


#API to generate the email which shall be used to get candidate referrals along with the questionaires
class candidate_referral(Resource):
    @token_required
    def post(self):
        data = request.get_json()

        required_fields = ['job_id', 'jobTitle', 'location','job_description','domain','clientName','industry']
        missing_fields = [field for field in required_fields if not data.get(field)]

        if missing_fields:
            response = {"error": f"Invalid input. The following fields are missing: {', '.join(missing_fields)}",
                        "status_code": 400}
            return make_response(jsonify(response), 400)
        
        
        try:
            subject,body,prompt = candidate_referral_helper(data).gen_email()  
            response = {
                "message":"Success",
                "messageList" : [{
                "subject":subject,
                "body":body,
                }],
                "response":"Candidate Referral Email",
                "search_query": None,
                "prompt": prompt
                
            }
            return make_response(jsonify(response),200)
        except Exception :
            response = {"error": "Internal Server Error",
                        "status_code":500}
            return make_response(jsonify(response),500)