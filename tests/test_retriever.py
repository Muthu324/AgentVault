from app.retriever import retrieve_documents

def test_retriever_finds_invoice():
    results = retrieve_documents("What is the name and invoice amount and status?", "tenant_1")

    assert len(results) > 0
    assert "$20,000" in results[0].page_content