from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("members", "0002_member_joined_date_member_phone"),
    ]

    operations = [
        migrations.AlterModelOptions(
            name="member",
            options={"ordering": ["lastname", "firstname"]},
        ),
        migrations.AlterField(
            model_name="member",
            name="joined_date",
            field=models.DateField(blank=True, null=True),
        ),
        migrations.AlterField(
            model_name="member",
            name="phone",
            field=models.IntegerField(blank=True, null=True),
        ),
    ]
