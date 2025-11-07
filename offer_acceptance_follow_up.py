from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.offer_acceptance_follow_up_helper import offer_acceptance_follow_up_helper
from helper.api_authentication_helper import token_required
from database.cosmos_db import cosmos_db_jd

class offer_acceptance_follow_up(Resource):

    """
    The below function aimed at generating email for the follow up on the job offer acceptance
    """
    @token_required
    def post(self):
        data = request.get_json()
         
        required_field = ['job_id','followUpNumber', 'jobTitle', 'clientName', 'location', 'jobCompanyName']
        missing_fields = [field for field in required_field if not data.get(field)]
        if missing_fields:
                response = {"error": f"Invalid input. The following fields are missing: {', '.join(missing_fields)}",
                            "status_code": 400}
                return make_response(jsonify(response), 400) 

        job_details = cosmos_db_jd("").find_item_in_cosmos(id=data['job_id'])
        if job_details == None or job_details == []:
            return make_response(jsonify({"error": "Data is not present for provided job_id","status_code": 400}), 400)
    
        try:
            subject, body, prompt = offer_acceptance_follow_up_helper(data,job_details).gen_email()
            response = {
                "message": "Success",
                "messageList": [{
                    "subject": subject,
                    "body": body,
                }],
                "response": "Offer Acceptance Follow Up",
                "search_query": None,
                "prompt": prompt

            }
            return make_response(jsonify(response), 200)
        except Exception as e:
            return make_response(jsonify({"error": str(e), "status_code": 500}),500)
