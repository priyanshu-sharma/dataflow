from django.db import models
from extensions.models import AutoTimestampedModel


class Tip(AutoTimestampedModel):
    """
    Tip model.
    """

    user_id = models.CharField(max_length=255)
    business_id = models.CharField(max_length=255)
    text = models.TextField()
    tip_date = models.DateTimeField()
    compliment_count = models.IntegerField()

    class Meta:
        db_table = 'df_tip'
        app_label = 'data_domain'

    @staticmethod
    def create(user_id, business_id, text, tip_date, compliment_count):
        """
        Create a Tip.
        """
        try:
            tip = Tip.objects.create(
                user_id=user_id,
                business_id=business_id,
                text=text,
                tip_date=tip_date,
                compliment_count=compliment_count,
            )
            tip.save()
            return tip
        except Exception as e:
            raise NotImplementedError
