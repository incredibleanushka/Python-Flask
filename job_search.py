from flask import request, jsonify, make_response
from flask_restful import Resource
from helper.job_search_helper import job_search_helper
from helper.api_authentication_helper import token_required



"""
The below class aimed at returning list of recommended jobIDs with description for the candidate Resume uploaded.
"""
class job_search(Resource):
	"""
	defining the API in post method
	"""
	@token_required
	def post(self):
		if 'file' not in request.files:
			return make_response(jsonify({'error': 'No file part',"status_code":422}),422)
 
		file1 = request.files['file']
		if file1.filename == '':
			return make_response(jsonify({'error': 'No selected file','status_code':400}),400)
			
		form_data = request.form

		response = job_search_helper(form_data,file1)
		return response