from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.location_insights_helper import location_insights_helper
from helper.api_authentication_helper import token_required

class location_insights(Resource):
    @token_required
    def post(self):                                   
        try:
            data = request.get_json()
            required_parameters = ["jobCompanyLocation", "jobDomain", "sender"]
            missing_parameters = [param for param in required_parameters if param not in data or not data[param]]
            if missing_parameters:
                return make_response(jsonify({"error": f"Missing parameters: {', '.join(missing_parameters)}"}), 400)

            job_company_name = data["jobCompanyName"]
            job_company_location = data["jobCompanyLocation"]
            job_domain = data["jobDomain"]
            sender = data["sender"]
            sender_name = request.json.get("senderName", "[SenderName]")
            sender_position = request.json.get("senderPosition","[SenderPosition]")
            sender_contact_number = request.json.get("senderPhoneNumber", "[SenderPhoneNumber]")
            sender_company_name = request.json.get("senderCompanyName", "[SenderCompanyName]")
            candidate_name = request.json.get("candidateName","[CandidateName]")
            sender_email_address = request.json.get("senderEmailAddress","[SenderEmailAddress]")
            client_name = request.json.get("clientName")

            subject, body, generated_text, prompt = location_insights_helper(job_company_name, job_company_location, job_domain,sender, sender_name,sender_position, sender_contact_number, sender_company_name,candidate_name,sender_email_address,client_name).get_email()  

            response = {"message": "Success", "messageList": [], "response": generated_text, "total_count": 0, "search_query": None, "prompt": prompt}
            response["messageList"] = [{"subject": subject, "body": body}]
            response["prompt"] = [prompt]
            response["total_count"] = len(response["messageList"])
            return make_response(jsonify(response), 200)

        except Exception as e:
            response = {"message": "Failure", "messageList": [], "response": "Location Insights email cannot be generated", "total_count": 0, "search_query": None, "prompt": ""}
            response["messageList"] = [{"subject": {"error" : str(e)}, "body": {"error" : str(e)}}]
            response["prompt"] = "Prompt can't be shared"
            response["total_count"] = len(response["messageList"])
            return make_response(jsonify(response), 500)