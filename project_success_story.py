from helper.project_success_story_helper import project_success_story_helper
from flask import request, jsonify
from flask_restful import Resource
from flask import make_response
from helper.api_authentication_helper import token_required
#API to generate the email which shall be used to send a mail candidate to share the project success stories
class project_success_story(Resource):
    @token_required
    def post(self):
        try:
            data = request.get_json()
            
            required_fields = ['projectName', 'projectDescription', 'projectAchievements']
            missing_fields = [field for field in required_fields if not data.get(field)]

            if missing_fields:
                response = {"error": f"Invalid input. The following fields are missing: {', '.join(missing_fields)}",
                            "status_code": 400}
                return make_response(jsonify(response), 400)
            

            subject,body,mailprompt = project_success_story_helper(data).gen_email()  
            response = {
                "message":"Success",
                "messageList" : [{          
                "subject":subject,
                "body":body
                }],
                "response":"Project Success Story",
                "search_query": None,
                "prompt": [mailprompt]
                
            }
            return make_response(jsonify(response),200)

        except Exception :
            response = {"error": "Internal Server Error",
                        "status_code":500}
            return make_response(jsonify(response),500)