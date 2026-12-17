# moorpermit-service

Small permit due-date service used to show the delivery practices in the report.
The Coastal Permits Agency is fictional. Standard library only.

    python3 -m unittest -v
    docker build -t moorpermit-service:local .
    cd infra && terraform init && terraform apply
