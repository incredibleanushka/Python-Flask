from helper.followup_rtr_helper import followup_rtr_helper
from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.api_authentication_helper import token_required


"""
The following class is designed to generate an follow-up with candidate on RTR form email.
"""
class followup_rtr(Resource):
    """defining the API in post method"""
    @token_required
    def post(self):
        try:
            data = request.get_json()

            required_fields = ['rtrEmailResponse','followUpNumber']
            missing_fields = [field for field in required_fields if not data.get(field)]

            if missing_fields:
                response = {"error": f"Invalid input. The following fields are missing: {', '.join(missing_fields)}",
                            "status_code": 400}
                return make_response(jsonify(response), 400)       

            subject, body, generated_text, prompt_first ,prompt_second = followup_rtr_helper(data).get_email()

            result = {'message': 'Success', 'messageList':[], 'response':'', 'serch_query':None, 'total_count':'', 'prompt':[], 'status_code':200}
            result['messageList'] = [{"subject":subject ,"body":body }]
            result['response'] = generated_text
            result['prompt'] = [{"promptfirst":prompt_first, "promptsecond":prompt_second}]
            result['total_count'] = len(result['messageList'])

            return make_response(jsonify(result),200)
            
        except Exception as e:
            result = {'message': 'Failure', 'messageList':[], 'response':'', 'serch_query':None, 'total_count':'', 'prompt':[], 'status_code':500}
            result['messageList'] = [{'subject':{'error':f'{e}'},'body':{'error':f'{e}'}}]
            result['response'] = "Can't be generate email."
            result['prompt'] = "Can't be show prompt"
            result['total_count'] = len(result['messageList'])
            
            return make_response(jsonify(result),500)
