from rest_framework import serializers
from .models import TransactionModel
class TransactionSerializer(serializers.ModelSerializer):

    added = serializers.DateField(source = "date" )
    class Meta:
        model = TransactionModel
        fields = ["id","name","type","added"]

    
    

        
    def to_representation(self, instance):
         data = super().to_representation(instance)
         data["added"] = instance.date.strftime("%d-%m-%y")
         data["hell0"]="hhh"
         return data
         


        



    def create(self, validated_data):
        user = self.context["request"].user
        return TransactionModel.objects.create(owner= user,**validated_data)
    

    def update(self, instance, validated_data):
        return super().update(instance, validated_data)


    