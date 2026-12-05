from rest_framework.response import Response

def success_response(message,data=None,status_code=200,**extra):

    return Response(
        {"status": True,"message": message,"data": data,**extra},
        status=status_code
    )

def error_response(message,errors=None,status_code=400,**extra):
    return Response(
        {"status": False,"message": message,"errors": errors,**extra}, 
        status=status_code
    )