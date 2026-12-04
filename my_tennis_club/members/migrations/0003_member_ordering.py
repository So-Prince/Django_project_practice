from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("members", "0002_member_joined_date_member_phone"),
    ]

    operations = [
        migrations.AlterModelOptions(
            name="member",
            options={"ordering": ["lastname", "firstname"]},
        ),
    ]
