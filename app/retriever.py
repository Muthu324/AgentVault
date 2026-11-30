import re
from pathlib import Path
from langchain_community.retrievers import BM25Retriever
from langchain_core.documents import Document

with open( "knowledge/customer_tenant.txt", "r", encoding="utf-8") as file:
    content = file.read()

sections = re.split(r"tenant_id\s*=\s*(tenant_\d+)", content)

documents = [
]
for i in range(1, len(sections), 2):
    section = sections[i + 1].strip()
    documents.append(
        Document(
            page_content=section,
            metadata={"source": "customer_tenant.txt", "tenant_id": sections[i].strip()}
        )
    )

#Build a seperate retriever for each tenant
tenant_retrievers = {}

for doc in documents:
    tenant_id = doc.metadata["tenant_id"]
    tenant_retrievers.setdefault(tenant_id, []).append(doc)

for tenant_id, tenant_documents in tenant_retrievers.items():
    tenant_retrievers[tenant_id] = BM25Retriever.from_documents(tenant_documents)

def retrieve_documents(query: str, tenant_id: str):
    if tenant_id not in tenant_retrievers:
        raise ValueError(f"No retriever found for tenant_id: {tenant_id}")
    
    retriever = tenant_retrievers[tenant_id]
    return retriever.invoke(query)

print(documents)



