from pathlib import Path

from analysis.project_executor import ProjectExecutor
from database.connection import DatabaseConnection
from database.reader import DatabaseReader


def main():

    print("=" * 60)
    print(" Catalog PIM v2.0")
    print("=" * 60)

    project_root = Path(__file__).resolve().parent

    print("Loading configuration...")

    connection = DatabaseConnection(project_root)

    print("Connecting MySQL...")

    connection.connect()

    reader = DatabaseReader(connection)

    print("Running project...")

    executor = ProjectExecutor(reader)

    result = executor.execute()

    output_dir = project_root / "output" / "sql"

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    sql_file = output_dir / "package.sql"

    executor.save_sql(str(sql_file))

    print()

    print("=" * 60)
    print("Execution summary")
    print("=" * 60)

    for key, value in result.items():

        if isinstance(value, dict):

            print(f"{key:15}: {len(value)}")

    print()

    stats = executor.statistics()

    print(stats)

    print()

    print("=" * 60)
    print(" Catalog PIM finished")
    print("=" * 60)

    connection.close()


if __name__ == "__main__":

    main()
