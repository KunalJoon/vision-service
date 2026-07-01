import azure.functions as func
import json

def main(req: func.HttpRequest)->func.HttpResponse:
    return func.HttpResponse(json.dumps({'message':'Scaffold project','supportedFeatures':['Face Detection','Brand Detection','Landmark Recognition']}),mimetype='application/json')