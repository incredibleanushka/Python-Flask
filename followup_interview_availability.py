from helper.followup_interview_availability_helper import followup_interview_availability_helper
from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.api_authentication_helper import token_required


"""
The following class is designed to generate an follow-up email for candidate of interview availability.
"""
class followup_interview_availability(Resource):
    """defining the API in post method"""
    @token_required
    def post(self):
        try:
            data = request.get_json()

            required_fields = ['interviewAvailbiltyEmailResponse', 'additionalDatails', 'followUpNumber']
            missing_fields = [field for field in required_fields if not data.get(field)]

            if missing_fields:
                response = {"error": f"Invalid input. The following fields are missing: {', '.join(missing_fields)}",
                            "status_code": 400}
                return make_response(jsonify(response), 400) 
            
            final_email, generated_text, prompt = followup_interview_availability_helper(data).get_email()

            result = {'message': 'Success', 'messageList':[], 'response':'', 'serch_query':None, 'total_count':'', 'prompt':'', 'status_code':200}
            result['messageList'] = [final_email]
            result['response'] = generated_text
            result['prompt'] = prompt
            result['total_count'] = len(result['messageList'])

            return make_response(jsonify(result),200)
            
        except Exception as e:
            result = {'message': 'Failure', 'messageList':[], 'response':'', 'serch_query':None, 'total_count':'', 'prompt':'', 'status_code':500}
            result['messageList'] = [{'final_email':{'error':f'{e}'}}]
            result['response'] = 'Can not be generate email.'
            result['prompt'] = 'Prompt can not be show'
            result['total_count'] = len(result['messageList'])
            
            return make_response(jsonify(result),500)
