from django.db import models
from extensions.models import AutoTimestampedModel


class Review(AutoTimestampedModel):
    """
    Review model.
    """

    review_id = models.CharField(max_length=255)
    user_id = models.CharField(max_length=255)
    business_id = models.CharField(max_length=255)
    stars = models.FloatField()
    useful = models.IntegerField()
    funny = models.IntegerField()
    cool = models.IntegerField()
    text = models.TextField()
    review_date = models.DateTimeField()

    class Meta:
        db_table = 'df_review'
        app_label = 'data_domain'

    @staticmethod
    def create(review_id, user_id, business_id, stars, useful, funny, cool, text, review_date):
        """
        Create a Review.
        """
        try:
            review = Review.objects.create(
                review_id=review_id,
                user_id=user_id,
                business_id=business_id,
                stars=stars,
                useful=useful,
                funny=funny,
                cool=cool,
                text=text,
                review_date=review_date,
            )
            review.save()
            return review
        except Exception as e:
            raise NotImplementedError
