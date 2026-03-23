from django.db import models

class TimeStampedModel(models.Model):
    """
    An abstract base model that provides self-updating
    `created_at` and `updated_at` fields.
    """
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SoftDeleteModel(models.Model):
    """
    An abstract base model that provides a flag for soft deletion.
    Instead of deleting records permanently, set `is_active = False`.
    """
    is_active = models.BooleanField(default=True)

    def delete(self, using=None, keep_parents=False):
        """Override delete to perform soft delete."""
        self.is_active = False
        self.save()

    def hard_delete(self, using=None, keep_parents=False):
        """Actually remove the record from the database."""
        super().delete(using, keep_parents)

    class Meta:
        abstract = True


class BaseModel(TimeStampedModel, SoftDeleteModel):
    """
    A combination of TimeStampedModel and SoftDeleteModel.
    Most concrete models in the project can inherit from this.
    """
    class Meta:
        abstract = True