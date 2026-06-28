from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response

from bson.objectid import ObjectId

from .mongodb import notes_collection



@api_view(["GET","POST"])
def notes(request):

    # READ ALL NOTES

    if request.method == "GET":

        data = notes_collection.find()

        result = []

        for note in data:

            note["_id"] = str(note["_id"])

            result.append(note)


        return Response(result)



    # CREATE NOTE

    elif request.method == "POST":

        note = request.data


        result = notes_collection.insert_one(
            note
        )


        note["_id"] = str(result.inserted_id)


        return Response(
            note,
            status=201
        )





@api_view(["PUT","DELETE"])
def note_detail(request,id):

    object_id = ObjectId(id)



    # UPDATE

    if request.method == "PUT":

        notes_collection.update_one(

            {
                "_id":object_id
            },

            {
                "$set":request.data
            }

        )


        return Response(
            {
                "message":"Note updated"
            }
        )



    # DELETE

    elif request.method == "DELETE":


        notes_collection.delete_one(

            {
                "_id":object_id
            }

        )


        return Response(
            {
                "message":"Note deleted"
            }
        )