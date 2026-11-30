import pytest

from app.retriever import retrieve_documents

def test_tenant_1_cannot_access_tenant_2_data():
    # Tenant 1 trying to access Tenant 2's data
    tenant_id = "tenant_1"
    query = "What is Dinesh invoice amount and status?"
    
    results = retrieve_documents(query, tenant_id)
    
    # Tenant 1 should not retrieve any documents related to Tenant 2
    assert len(results) == 0

    for document in results:
        assert document.metadata["tenant_id"] == tenant_id

def test_tenant_2_cannot_access_tenant_1_data():
    # Tenant 2 trying to access Tenant 1's data
    tenant_id = "tenant_2"
    query = "What is Muthu invoice amount and status?"
    
    results = retrieve_documents(query, tenant_id)
    
    # Tenant 2 should not retrieve any documents related to Tenant 1
    assert len(results) == 0

    for document in results:
        assert document.metadata["tenant_id"] == tenant_id

def test_tenant_1_can_access_own_data():
    # Tenant 1 accessing its own data
    tenant_id = "tenant_1"
    query = "What is Muthu invoice amount and status?"
    
    results = retrieve_documents(query, tenant_id)
    
    # Tenant 1 should retrieve documents related to Tenant 1
    assert len(results) > 0

    for document in results:
        assert document.metadata["tenant_id"] == tenant_id


def test_tenant_2_can_access_own_data():

    # Tenant 2 accessing its own data
    tenant_id = "tenant_2"
    query = "What is Dinesh invoice amount and status?"
    
    results = retrieve_documents(query, tenant_id)
    
    # Tenant 2 should retrieve documents related to Tenant 2
    assert len(results) > 0

    for document in results:
        assert document.metadata["tenant_id"] == tenant_id

def unauthorized_tenant_access():
    # Simulate an unauthorized tenant trying to access data
    tenant_id = "unauthorized_tenant"
    query = "What is Muthu invoice amount and status?"
    
    with pytest.raises(ValueError) as excinfo:
        retrieve_documents(query, tenant_id)
    
    assert "No retriever found for tenant_id" in str(excinfo.value)