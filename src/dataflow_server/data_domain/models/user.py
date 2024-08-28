from django.db import models
from extensions.models import AutoTimestampedModel


class User(AutoTimestampedModel):
    """
    User model.
    """

    user_id = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    review_count = models.IntegerField()
    yelping_since = models.CharField(max_length=255)
    useful = models.IntegerField()
    funny = models.IntegerField()
    cool = models.IntegerField()
    fans = models.IntegerField()
    average_stars = models.FloatField()
    compliment_hot = models.IntegerField()
    compliment_more = models.IntegerField()
    compliment_profile = models.IntegerField()
    compliment_cute = models.IntegerField()
    compliment_list = models.IntegerField()
    compliment_note = models.IntegerField()
    compliment_plain = models.IntegerField()
    compliment_cool = models.IntegerField()
    compliment_funny = models.IntegerField()
    compliment_writer = models.IntegerField()
    compliment_photos = models.IntegerField()

    class Meta:
        db_table = 'df_user'
        app_label = 'data_domain'

    @staticmethod
    def create(
        user_id,
        name,
        review_count,
        yelping_since,
        useful,
        funny,
        cool,
        fans,
        average_stars,
        compliment_hot,
        compliment_more,
        compliment_profile,
        compliment_cute,
        compliment_list,
        compliment_note,
        compliment_plain,
        compliment_cool,
        compliment_funny,
        compliment_writer,
        compliment_photos,
    ):
        """
        Create a User.
        """
        try:
            user = User.objects.create(
                user_id=user_id,
                name=name,
                review_count=review_count,
                yelping_since=yelping_since,
                useful=useful,
                funny=funny,
                cool=cool,
                fans=fans,
                average_stars=average_stars,
                compliment_hot=compliment_hot,
                compliment_more=compliment_more,
                compliment_profile=compliment_profile,
                compliment_cute=compliment_cute,
                compliment_list=compliment_list,
                compliment_note=compliment_note,
                compliment_plain=compliment_plain,
                compliment_cool=compliment_cool,
                compliment_funny=compliment_funny,
                compliment_writer=compliment_writer,
                compliment_photos=compliment_photos,
            )
            user.save()
            return user
        except Exception as e:
            raise NotImplementedError
