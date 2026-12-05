استورد typer
من typer.testing استورد CliRunner
تطبيق = typer.Typer()
@تطبيق.command()
دالة سلام(اسم: str, تكرار: int = 1):
    لكل _ في نطاق(تكرار):
        typer.echo(f"أهلاً يا {اسم}")
اطبع(CliRunner().invoke(تطبيق, ["عمار", "--تكرار", "2"]).output.strip())
