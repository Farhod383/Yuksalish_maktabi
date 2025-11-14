from rest_framework import serializers
from .models import School, Class, Subject, TeacherSubjectClass


class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = "__all__"


class ClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = Class
        fields = "__all__"


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = "__all__"


class TeacherSubjectClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeacherSubjectClass
        fields = "__all__"
