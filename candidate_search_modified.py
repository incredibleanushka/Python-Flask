from flask import request, jsonify
from flask_restful import Resource
from helper.candidate_search_modified_helper import candidate_search_modified_helper
from helper.api_authentication_helper import token_required
"""
The following class is designed to search for candidate against a JobID.
"""
class candidate_search_modified(Resource):
    """defining the API in post method"""
    @token_required
    def post(self): 
        try:
            data = request.get_json()
            if data['id'] == '':
                return jsonify({"message":"error","messageList":[],"response":"Missing 'jobID' in request body","total_count":0})

            response = candidate_search_modified_helper(data)
            return response

        except Exception as _:
            return jsonify({"message":"Success","messageList":[],"response":"Service is not running, Retry again..","total_count":0,"search_query":None,"prompt":None,"matched_records":0})
