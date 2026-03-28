from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Task, Note, UserPreference
from .serializers import TaskSerializer, NoteSerializer
from .nlp import process_input

def save_preference(key, value):
    UserPreference.objects.update_or_create(
        key=key,
        defaults={"value": value}
    )

@api_view(['POST'])
def assistant_chat(request):
    user_input = request.data.get("message")
    intent = process_input(user_input)

    if "i like" in user_input:
        pref = user_input.replace("i like", "").strip()
        save_preference("interest", pref)
        return Response({"response": f"I'll remember you like {pref}!"})

    if intent == "add_task":
        title = user_input.replace("add task", "").strip()
        Task.objects.create(title=title)
        return Response({"response": f"Task '{title}' added!"})

    elif intent == "show_tasks":
        tasks = Task.objects.all()
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)

    elif intent == "add_note":
        content = user_input.replace("add note", "").strip()
        Note.objects.create(content=content)
        return Response({"response": "Note saved!"})
    elif intent == "greeting":
        return Response({"response": "Hello Niranjan! 👋 How can I help you?"})

    else:
        return Response({"response": "Sorry, I didn't understand that."})