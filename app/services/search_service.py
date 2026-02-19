from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.dataset import Dataset
from app.models.column import ColumnModel


def search_service(query: str, db: Session):

    query_lower = query.lower()
    results = []

    # Fetch datasets once
    datasets = db.query(Dataset).all()

    for dataset in datasets:

        priority = None

        # Priority 1: Table name
        if query_lower in dataset.table_name.lower():
            priority = 1

        # Priority 2: Column name (only if table didn't match)
        if priority is None:
            for col in dataset.columns:  # uses relationship
                if query_lower in col.name.lower():
                    priority = 2
                    break

        # Priority 3: Schema name
        if priority is None and query_lower in dataset.schema_name.lower():
            priority = 3

        # Priority 4: Database name
        if priority is None and query_lower in dataset.database_name.lower():
            priority = 4

        if priority is not None:
            results.append((priority, dataset))

    # Deduplicate by keeping lowest priority match
    unique = {}
    for priority, dataset in results:
        if dataset.fqn not in unique or priority < unique[dataset.fqn][0]:
            unique[dataset.fqn] = (priority, dataset)

    # Sort by priority
    sorted_results = sorted(unique.values(), key=lambda x: x[0])

    return [
        {
            "fqn": dataset.fqn,
            "source_type": dataset.source_type,
            "priority": priority
        }
        for priority, dataset in sorted_results
    ]
