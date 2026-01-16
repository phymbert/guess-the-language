from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Candidate",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("first_name", models.CharField(max_length=80)),
                ("last_name", models.CharField(max_length=80)),
                ("email", models.EmailField(max_length=254)),
                ("started_at", models.DateTimeField(default=django.utils.timezone.now)),
                ("finished_at", models.DateTimeField(blank=True, null=True)),
                ("score", models.PositiveIntegerField(default=0)),
            ],
        ),
        migrations.CreateModel(
            name="QuizSettings",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("max_time_seconds", models.PositiveIntegerField(default=300)),
            ],
        ),
        migrations.CreateModel(
            name="Snippet",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=120)),
                ("code", models.TextField()),
                ("option_a", models.CharField(max_length=40)),
                ("option_b", models.CharField(max_length=40)),
                ("option_c", models.CharField(max_length=40)),
                ("correct_language", models.CharField(max_length=40)),
            ],
        ),
        migrations.CreateModel(
            name="Answer",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("selected_language", models.CharField(max_length=40)),
                ("is_correct", models.BooleanField(default=False)),
                (
                    "candidate",
                    models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="answers", to="game.candidate"),
                ),
                ("snippet", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to="game.snippet")),
            ],
            options={
                "unique_together": {("candidate", "snippet")},
            },
        ),
    ]
