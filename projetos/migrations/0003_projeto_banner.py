from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('projetos', '0002_alter_integrante_matricula_alter_projeto_resumo_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='projeto',
            name='banner',
            field=models.ImageField(blank=True, upload_to='banners/', verbose_name='banner'),
        ),
    ]
