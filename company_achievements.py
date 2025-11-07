from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.doc_converter_helper import doc_converter
from helper.company_achievements_helper  import company_achievements_helper
from helper.api_authentication_helper import token_required

class company_achievements_email(Resource):
   
    @token_required
    def post(self):
        try:
            sender_name, sender_position, sender_phone_number, sender_email, sender_company_name = "", "", "", "", ""
            company_name = request.json["companyName"]
          
            recipient_name = request.json["recipientName"]
           
            recipient_domain =  request.json["recipientDomain"]
          
            achievements_type = request.json["achievementsType"]

            sender_name = request.json.get("senderName")
            sender_position = request.json.get("senderPosition")
            sender_email = request.json.get("senderEmail")
            sender_phone_number = request.json.get("senderPhoneNumber")
            sender_company_name = request.json.get("senderCompanyName")

           
            
            if not all([company_name, recipient_name, recipient_domain, achievements_type]):
                return make_response(jsonify({"error": "Invalid input. 'company name', 'recipient name', 'recipient domain', 'achievements type'are required.", "status_code": 400}), 400)

            subject,prompt,body = company_achievements_helper(company_name , recipient_name,recipient_domain,achievements_type,sender_name, sender_position, sender_phone_number, sender_email,sender_company_name) 

            result = {"message":"Success","messageList":[{"subject":subject,"body":body}],"response":"Company Achievements","total_count":1,"search_query":None, "prompt":prompt,"matched_records":0,"status_code": 200}
            return make_response(jsonify(result),200)
        
        except Exception as e:
            result={"message":"Failure","messageList":[{"error": str(e),"status_code":500}],"response":"company achievements can not be shared","total_count":1,"search_query":None, "prompt":"Dummy Prompt","matched_records":0,"status_code": 500}
            return make_response(jsonify(result),500)