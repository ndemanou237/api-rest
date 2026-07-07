from api.models import Product
from rest_framework import serializers

class ProductSerializer1(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S", read_only=True)
    updated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S", read_only=True)
    email = serializers.EmailField(write_only=True)
    name = serializers.CharField(max_length=255)
    price_in_euros = serializers.SerializerMethodField()
    description_in_euros = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ['name','price','description','created_at', 'updated_at','price_in_euros','description_in_euros']
        # read_only_fields = ['created_at', 'updated_at']
        excludes = ['created_at', 'updated_at']

    def get_price_in_euros(self, obj):
        return obj. get_price_in_euros()

    def get_description(self, obj)  :
        return obj.get_description() 

    def validate_name(self, value):
        if value in ['shadow','noir']:
            raise serializers.ValidationError('you are not allowed to use this name')
        return value

    def create(self, validated_data):
        email = validated_data.pop('email')
        print('email:', email)
        return super().create(validated_data)

class ProductSerializer2(serializers.Serializer):
    name = serializers.CharField(max_length=255)
    price = serializers.DecimalField(max_digits=10,decimal_places=2)
    description = serializers.CharField()        