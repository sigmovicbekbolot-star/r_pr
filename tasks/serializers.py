from rest_framework import serializers
from .models import Task

# class TaskSerializer(serializers.ModelSerializer):

#     def validate_title(self, value):
#         if len(value) < 5:
#             raise serializers.ValidationError('Title is too short'
                                              
# )
#         return value
    
#     class Meta:
#         model = Task
#         fields = "__all__"



class TaskSerializer(serializers.ModelSerializer):

    def validate(self, data):
        if data.get("is_done") and not data.get("description"):
            raise serializers.ValidationError("Description is required if task is done")
        return data
    
    def create(self, validated_data):
        return Task.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.title = validated_data.get('title', instance.title)
        instance.description = validated_data.get('description', instance.description)
        instance.save()
        return instance
    



        
    # owner_username = serializers.ReadOnlyField(source='owner.username')

    # class Meta:
    #     model = Task
    #     fields = [
    #         'id',
    #         'title',
    #         'description',
    #         'owner',
    #         'owner_username',
    #         'is_done',
    #         'created_at'
    #         'updated_at'
    #     ]
    #     read_only_fields = [
    #         'id',
    #         'owner',
    #         'owner_username',
    #         'created_at',
    #         'updated_at'
    #     ]