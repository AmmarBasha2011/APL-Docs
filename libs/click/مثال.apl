استورد click
من click.testing استورد CliRunner
@click.command()
@click.option("--اسم", default="عالم")
دالة سلام(اسم):
    click.echo(f"أهلاً يا {اسم}")
اطبع(CliRunner().invoke(سلام, ["--اسم", "عمار"]).output.strip())
