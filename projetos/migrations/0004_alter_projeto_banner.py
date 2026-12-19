import django.core.validators
import projetos.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('projetos', '0003_projeto_banner'),
    ]

    operations = [
        migrations.AlterField(
            model_name='projeto',
            name='banner',
            field=models.ImageField(blank=True, upload_to='banners/', validators=[django.core.validators.FileExtensionValidator(['jpg', 'jpeg', 'png']), projetos.validators.validar_tamanho_arquivo], verbose_name='banner'),
        ),
    ]
