from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.overlap_explanation_helper import overlap_explanation_helper
from helper.api_authentication_helper import token_required
from database.cosmos_db import cosmos_db_jd

class overlap_explanation(Resource):
    """defining the API in post method"""
    @token_required
    def post(self): 
        try:
            data = request.get_json()

            required_field = ['job_id','sender', 'companyName', 'gapsOverlaps']
            missing_field = [fields for fields in required_field if not data.get(fields)]
            if missing_field:
                result = {'error':f"Invalid Input. the following fileds missing. {', '.join(missing_field)}",'status_code':400}
                return make_response(jsonify(result),400)
                
            job_details = cosmos_db_jd("").find_item_in_cosmos(id=data['job_id'])
          
            if job_details == None or job_details == []:
                return make_response(jsonify({"error": "Data is not present for provided job_id","status_code": 400}), 400)
          
            result = overlap_explanation_helper(data, job_details)
            
            if "error" in result:
                return make_response(jsonify({"error": result["error"], "status_code": 500}), 500)
            
            subject = result["subject"]
            body = result["body"]
            prompt2 = result["prompt2"]
            
            result = {
                "message": "Success",
                "messageList": [{"subject": subject, "body": body}],
                "response": "Overlap explained",
                "total_count": 1,
                "search_query": "",
                "prompt": [prompt2],
                "matched_records": 1,
                "status_code": 200
            }
            
            return make_response(jsonify(result), 200)
        
        except Exception as e:
            
            result = {
                "message": "Failure",
                "messageList": [{"subject": {"error": f"{e}"}, "body": {"error": f"{e}"}}],
                "response": "overlap can not be explained",
                "total_count": 0,
                "search_query": "",
                "prompt": "Prompt can't be shared",
                "matched_records": 0,
                "status_code": 500
            }
            return make_response(jsonify(result), 500)
