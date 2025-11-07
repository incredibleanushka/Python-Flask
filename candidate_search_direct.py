from flask import request,jsonify,make_response
from flask_restful import Resource
from helper.candidate_search_direct_helper import candidate_search_direct_helper
from helper.api_authentication_helper import token_required
"""
The following class is designed to search for candidate against a JobID.
"""
class candidate_search_direct(Resource):
    """defining the API in post method"""
    @token_required
    def post(self): 
        try:
            data = request.get_json()
            if data['searchqry'] == '':
                return make_response(jsonify({"message":"error","messageList":[],"response":"Missing 'Query' in request body","total_count":0}),400)

            response = candidate_search_direct_helper(data)
            return make_response(response,200)

        except Exception as e:
            print(e)
            return make_response(jsonify({"message":"Failure","messageList":[],"response":"Service is not running, Retry again..","total_count":0,"search_query":None,"prompt":None,"matched_records":0}),500)

