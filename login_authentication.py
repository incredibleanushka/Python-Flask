from flask import request, jsonify
from flask_restful import Resource
from helper.login_authentication_helper import login_authentication_helper
from helper.secret_tokens_cosmos_helper import generate_sha256_hash

#Class for defining API for login authentication and token supply 
class login_authentication(Resource):
    #post method for login authentication and token supply
    def post(self):
        try:
            username=request.json["username"]
            pass_hash=request.json["password"]
        except Exception as _:
            username=False
            pass_hash=False
        
        error_message=""
         
        if not (username and pass_hash):
            result={"message":"Failure","messageList":[],"response":"Cannot Authenticate","total_count":0,"search_query":"", "prompt":"","matched_records":0}
            result["prompt"]="Prompt can't be shared"
            result["messageList"].append({"secret_key":"Please provide valid inputs for authentication","authentication":False,"error":"Please provide valid inputs for authentication"})
            result["total_count"]=len(result["messageList"])
            return jsonify(result) 
        
        auth_status,res=login_authentication_helper(username,pass_hash)
        
        message="Successful"
        if auth_status:
            response_status="Authentication Successful"
            error_message=""
        else:
            if res== "Expired Credentials/Authorization":
                error_message="Your Credentials have been expired already"
            else:
                error_message="Invalid Credentials"
                res="Invalid Credentials"
            
            response_status="Authentication Failed"                
            message="Failure"
            
       
        result={"message":message,"messageList":[],"response":response_status,"total_count":0,"search_query":"", "prompt":"","matched_records":0}
        result["prompt"]="Prompt can't be shared"
        result["messageList"].append({"authentication":auth_status,"secret_key":res,"error":error_message})
        result["total_count"]=len(result["messageList"])
        
        return jsonify(result)

          