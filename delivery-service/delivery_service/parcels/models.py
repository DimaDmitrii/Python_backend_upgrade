from django.db import models


class ParcelType(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return f"ParcelType model - name: {self.name}"


class Parcel(models.Model):
    name = models.CharField(max_length=255)
    weight = models.FloatField()
    declared_value_usd = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.ForeignKey(
        ParcelType,
        on_delete=models.PROTECT,
        related_name='parcels'
    )

    delivery_cost_rub = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    session_key = models.CharField(max_length=40)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Parcel model - name: {self.name}, \
                .\n..\tweight: {self.weight}, \
                \n..\ttype: {self.type}, \
                \n..\tparcel_cost: {self.declared_value_usd}, \
                \n..\tdelivery_cost: {self.delivery_cost_rub}, \
                \n..\tsession_key: {self.session_key}, \
                \n..\tcreated_at: {self.created_at}"
