from helper.new_partnership_announcements_helper import new_partnership_announcements_helper
from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.api_authentication_helper import token_required
 
"""
API to generate the email for candiadte, to telling candidate about latest news from [Company Name], New Partnership announcements
"""
class new_partnership_announcements(Resource):
    @token_required
    def post(self):                                   
        try:
            data = request.get_json()
           
            required_fields = ['partnerCompanyName', 'parentCompanyName', 'descriptionPartnership']
            missing_fields = [field for field in required_fields if not request.json.get(field)]

            if missing_fields:
                response = {"error": f"Invalid input. The following fields are missing: {', '.join(missing_fields)}",
                            "status_code": 400}
                return make_response(jsonify(response), 400)
                
            subject, body, generated_text, prompt = new_partnership_announcements_helper(data).get_email()  

            response = {"message":"Success","messageList" : [], "response":generated_text, "total_count":0, "search_query": None, "prompt": [],"status_code":200}
            response["messageList"] = [{"subject":subject,"body":body}]
            response["prompt"] = [prompt]
            response["total_count"] = len(response["messageList"])
            return make_response(jsonify(response),200)

        except Exception as e:
            response = {"message":"Failure","messageList" : [],"response":"New Partnership Announcements email cannot be generated", "total_count":0, "search_query": None, "prompt": [],"status_code":500}
            response["messageList"] = [{"subject":{"error" : f"{e}"},"body":{"error" : f"{e}"}}]
            response["prompt"] = "Prompt can't be shared"
            response["total_count"] = len(response["messageList"])
            return make_response(jsonify(response),500)

      