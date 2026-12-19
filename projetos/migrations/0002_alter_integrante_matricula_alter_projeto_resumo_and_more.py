import django.core.validators
import projetos.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('projetos', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='integrante',
            name='matricula',
            field=models.CharField(max_length=14, validators=[django.core.validators.RegexValidator('^\\d{14}$', 'A matrícula deve ter exatamente 14 dígitos.')], verbose_name='matrícula'),
        ),
        migrations.AlterField(
            model_name='projeto',
            name='resumo',
            field=models.TextField(validators=[projetos.validators.validar_minimo_palavras], verbose_name='resumo'),
        ),
        migrations.AlterField(
            model_name='projeto',
            name='titulo',
            field=models.CharField(max_length=120, unique=True, validators=[django.core.validators.MinLengthValidator(10)], verbose_name='título'),
        ),
    ]
