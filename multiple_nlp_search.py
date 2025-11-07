from flask import request, jsonify,make_response
from flask_restful import Resource
from helper.multiple_nlp_search_helper import multiple__nlp_search_helper
import json
from database.cosmos_db import cosmos_db_jd
from helper.api_authentication_helper import token_required

"""
Class for generating multiple NLP search strings candidates based on the given JD
"""

RESP_ERROR = "Please provide valid inputs for job description, mandatory keywords and preferred keywords"
class multiple_nlp_search(Resource):
    @token_required
    def post(self):
        data = request.get_json()
        required_fields = ['job_id','jobTitle']
        missing_fields = [field for field in required_fields if not data.get(field)]

        if missing_fields:
            response = {"error": f"Invalid input. The following fields are missing: {', '.join(missing_fields)}",
                        "status_code": 400}
            return make_response(jsonify(response), 400)
        try:
            search_strings,prompt = multiple__nlp_search_helper(data).generate_nlp_search_string()
            response = {
                "message":"Success",
                "messageList" : [search_strings],
                "response": "Multiple Boolean Search String",
                "search_query": None,
                "prompt": prompt
            }
            return make_response(jsonify(response),200)
        except Exception :
            response = {"error": "Internal Server Error",
                        "status_code":500}
            return make_response(jsonify(response),500)

        