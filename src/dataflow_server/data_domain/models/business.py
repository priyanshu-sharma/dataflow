from django.db import models
from extensions.models import AutoTimestampedModel


class Business(AutoTimestampedModel):
    """
    Business model.
    """

    business_id = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=255)
    state = models.CharField(max_length=255)
    postal_code = models.CharField(max_length=20)
    latitude = models.FloatField()
    longitude = models.FloatField()
    stars = models.FloatField()
    review_count = models.IntegerField()
    is_open = models.IntegerField()
    categories = models.TextField()

    class Meta:
        db_table = 'df_business'
        app_label = 'data_domain'

    @staticmethod
    def create(
        business_id,
        name,
        address,
        city,
        state,
        postal_code,
        latitude,
        longitude,
        stars,
        review_count,
        is_open,
        categories,
    ):
        """
        Create a Business.
        """
        try:
            business = Business.objects.create(
                business_id=business_id,
                name=name,
                address=address,
                city=city,
                state=state,
                postal_code=postal_code,
                latitude=latitude,
                longitude=longitude,
                stars=stars,
                review_count=review_count,
                is_open=is_open,
                categories=categories,
            )
            business.save()
            return business
        except Exception as e:
            raise NotImplementedError
