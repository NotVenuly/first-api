from flask import Flask, request, jsonify
from flask_restful import Api, Resource, reqparse
import argparse

app = Flask(__name__)
api = Api(app)

names = {"tim": {"age": 19, "gender": "male"},
         "bill": {"age": 70, "gender": "male"}}

video_put_args = reqparse.RequestParser()
video_put_args.add_argument("name", type = str, help = "Name of the video", required = True)
video_put_args.add_argument("views", type = int, help = "views of the video", required = True)
video_put_args.add_argument("likes", type = int, help = "likes of the video", required = True)

videos = {}

@app.route("/")
def home():
    return f"hii everybody"

@app.route("/video/<int:video_id>", methods=["GET"])

def get(video_id):
    return jsonify(videos[video_id])

@app.route("/video/<int:video_id>", methods=["PUT"])
def put(video_id):
    args = video_put_args.parse_args()
    return {video_id: args}

if __name__=="__main__":
    app.run(debug=True)











# class HelloWorld(Resource):
#     def get(self, name):
#         return jsonify(names[name])
# class Video(Resource):
#     def get(self, video_id):
#         return videos[video_id]
    
#     def put(self, video_id):