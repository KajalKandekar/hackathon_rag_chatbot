from pathlib import Path
from fpdf import FPDF

PDF_DIR = Path("data/pdfs")
PDF_DIR.mkdir(parents=True, exist_ok=True)

# Diverse content sections for varied pages
ML_PAGES = [
    "Machine Learning Fundamentals - Definition and Overview. Machine learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed. It forms the foundation of modern AI applications.",
    "Supervised Learning Techniques. Supervised learning involves training algorithms on labeled data where both inputs and outputs are known. Common algorithms include linear regression, decision trees, support vector machines, and neural networks. This approach is effective for classification and regression tasks.",
    "Unsupervised Learning and Clustering. Unsupervised learning discovers hidden patterns in unlabeled data. Techniques include k-means clustering, hierarchical clustering, and principal component analysis. These methods are valuable for exploratory data analysis and feature extraction.",
    "Reinforcement Learning and Decision Making. Reinforcement learning trains agents through reward signals. The agent learns optimal policies by interacting with environments. Applications include game playing, robotics, and autonomous systems.",
    "Deep Learning and Neural Networks. Deep learning uses artificial neural networks with multiple layers to learn hierarchical representations. Convolutional Neural Networks excel at image tasks. Recurrent Neural Networks handle sequential data effectively.",
    "Model Evaluation and Performance Metrics. Evaluating ML models requires understanding accuracy, precision, recall, F1-score, and AUC-ROC curves. Cross-validation techniques ensure models generalize well. Overfitting and underfitting must be carefully managed.",
    "Feature Engineering and Data Preparation. Feature engineering creates meaningful variables from raw data. Techniques include scaling, normalization, encoding, and dimensionality reduction. Data quality significantly impacts model performance.",
    "Transfer Learning and Pre-trained Models. Transfer learning leverages knowledge from one task to improve performance on another. Pre-trained models like BERT and ResNet reduce training time and data requirements substantially.",
    "Ensemble Methods and Model Combining. Ensemble methods combine multiple models to improve predictions. Techniques include bagging, boosting, and stacking. Random forests and gradient boosting machines are powerful ensemble methods.",
    "ML Deployment and Production Systems. Deploying ML models requires containerization, monitoring, and continuous integration. MLOps practices ensure model reliability and maintainability. Version control for models is essential.",
    "Interpretability and Explainable AI. Model interpretability helps understand predictions and build trust. Techniques include SHAP values, LIME, and attention mechanisms. Explainable AI is crucial for regulated industries.",
    "Advanced Topics and Research Frontiers. Few-shot learning, meta-learning, and federated learning represent cutting-edge research. Quantum machine learning and neuromorphic computing are emerging fields with great potential.",
]

AI_PAGES = [
    "Artificial Intelligence Overview. Artificial Intelligence is the broader field that enables machines to perform tasks that normally require human intelligence, such as reasoning, learning, perception, and language understanding.",
    "History of AI. AI research began in the 1950s with early symbolic systems and logic reasoning. Milestones include expert systems, machine learning, and modern neural network breakthroughs.",
    "AI vs Machine Learning. Machine learning is a subset of AI focused on learning from data. AI includes rule-based systems, planning, reasoning, and perception in addition to learning.",
    "AI Applications. AI powers speech recognition, computer vision, autonomous vehicles, recommendation systems, and intelligent assistants. It is applied across healthcare, finance, transportation, and entertainment.",
    "AI Techniques. Techniques include search algorithms, knowledge representation, machine learning, deep learning, and reinforcement learning. Each approach solves different kinds of intelligence problems.",
    "Natural Language Understanding. NLU enables machines to interpret meaning in text and speech. It supports translation, question answering, and conversational AI.",
    "Computer Vision. Computer vision allows machines to interpret images and video. It includes object detection, image segmentation, and scene understanding.",
    "Planning and Decision Making. AI can plan actions to achieve goals using search and optimization. This is used in robotics, game playing, and autonomous systems.",
    "AI Ethics and Safety. Ethical AI covers fairness, transparency, privacy, and accountability. Safe AI design reduces harm from biased or unreliable systems.",
    "AI Agents and Autonomy. Autonomous agents perceive their environment, make decisions, and act without human intervention. Examples include robots and intelligent software agents.",
    "Knowledge Representation. Knowledge representation encodes facts, rules, and relationships about the world. It enables reasoning and inference in AI systems.",
    "Future of AI. Future AI may include general intelligence, better collaboration with humans, and advanced decision support. Research continues on trust, interpretability, and efficiency.",
]

NLP_PAGES = [
    "Natural Language Processing Overview. NLP is a branch of artificial intelligence that focuses on the interaction between computers and human language. It enables machines to understand, interpret, and generate text and speech.",
    "Text Preprocessing and Tokenization. Preprocessing includes lowercasing, removing punctuation, and tokenization. Stemming and lemmatization reduce words to base forms. Stop word removal helps focus on meaningful content.",
    "Word Embeddings and Representations. Word2Vec creates dense vector representations of words. GloVe embeddings capture semantic and syntactic word relationships. FastText handles out-of-vocabulary words effectively.",
    "Sequence Models and RNNs. Recurrent Neural Networks process sequential data like text. LSTMs and GRUs solve the vanishing gradient problem. Bidirectional models capture context from both directions.",
    "Attention Mechanisms and Transformers. The attention mechanism allows models to focus on relevant parts of input. Transformer architecture revolutionized NLP with self-attention. BERT and GPT models achieve state-of-the-art results.",
    "Machine Translation and Sequence-to-Sequence Models. Encoder-decoder architecture enables translation between languages. Attention improves translation quality significantly. Multilingual models handle multiple languages in single models.",
    "Named Entity Recognition and Information Extraction. NER identifies people, organizations, and locations in text. Information extraction automates knowledge base creation. Relation extraction identifies relationships between entities.",
    "Sentiment Analysis and Opinion Mining. Sentiment analysis classifies text as positive, negative, or neutral. Aspect-based sentiment analysis identifies opinions about specific aspects. Emotion detection recognizes fine-grained emotional states.",
    "Question Answering Systems. QA systems retrieve answers to natural language questions. Machine reading comprehension tests deep text understanding. Knowledge-based QA systems combine retrieval with reasoning.",
    "Text Classification and Categorization. Text classification assigns documents to predefined categories. Multi-label classification handles documents in multiple categories. Hierarchical classification organizes categories into taxonomies.",
    "Language Generation and Summarization. Text generation creates new content from learned patterns. Abstractive summarization creates summaries by generating new sentences. Extractive summarization selects important existing sentences.",
    "Conversational AI and Dialogue Systems. Dialogue systems simulate human conversation. Intent recognition understands user goals. Slot filling extracts relevant information from user utterances.",
]

DEEP_LEARNING_PAGES = [
    "Deep Learning Fundamentals and Neural Architecture. Deep learning uses artificial neural networks with multiple layers. The layers progressively extract higher-level features from raw input. Deep architectures enable learning of complex patterns.",
    "Convolutional Neural Networks for Vision. CNNs excel at image recognition and computer vision tasks. Convolutional layers extract spatial features through filters. Pooling layers reduce dimensionality while preserving important features.",
    "Recurrent Neural Networks and Sequences. RNNs process sequences by maintaining hidden state. LSTM units manage long-term dependencies through gates. GRUs provide similar functionality with fewer parameters.",
    "Backpropagation and Training Algorithms. Backpropagation efficiently computes gradients through the network. Gradient descent optimizes weights using gradient information. Stochastic gradient descent enables efficient training on large datasets.",
    "Activation Functions and Non-linearity. ReLU activations dominate modern deep learning. Sigmoid and tanh provide smooth bounded outputs. Activation functions introduce non-linearity enabling complex function approximation.",
    "Regularization and Preventing Overfitting. Dropout randomly deactivates neurons during training. L1 and L2 regularization penalize large weights. Batch normalization stabilizes training and acts as regularizer.",
    "Optimization Techniques and Learning Rates. Adam optimizer combines momentum and adaptive learning rates. RMSprop maintains per-parameter learning rates. Learning rate scheduling adjusts rates during training.",
    "Convolutional Architectures and ImageNet. AlexNet pioneered deep CNN successes. VGG demonstrated effectiveness of depth. ResNet introduced residual connections enabling very deep networks.",
    "Recurrent Architectures and Sequence Models. Bidirectional RNNs process sequences in both directions. Attention mechanisms focus on relevant inputs. Transformer architecture replaced RNNs in many applications.",
    "Autoencoders and Unsupervised Learning. Autoencoders learn compressed representations through reconstruction. Variational autoencoders generate diverse new samples. Denoising autoencoders learn robust features.",
    "Generative Adversarial Networks. GANs pit generator and discriminator networks against each other. Generators create realistic synthetic data. Discriminators distinguish real from generated samples.",
    "Transfer Learning and Fine-tuning. Pre-trained models transfer knowledge to new tasks. Feature extraction reuses earlier layers of trained networks. Fine-tuning adapts pre-trained models to specific tasks.",
]

DATA_ENGINEERING_PAGES = [
    "Data Engineering Principles and Pipeline Architecture. Data engineering builds systems to collect, process, and store data. Pipelines orchestrate data flow through multiple stages. Scalability handles growing data volumes effectively.",
    "ETL Processes and Data Integration. Extract step retrieves data from source systems. Transform step cleans, validates, and enriches data. Load step moves processed data to target systems.",
    "Data Warehousing and Data Lakes. Data warehouses store structured data optimized for analytics. Data lakes store raw data in flexible formats. Data catalogs track metadata about available datasets.",
    "Stream Processing and Real-time Data. Stream processing handles continuous data flows. Apache Kafka provides distributed message streaming. Flink and Spark Streaming enable real-time analytics.",
    "Distributed Computing and Apache Spark. Spark provides distributed data processing framework. RDDs represent immutable distributed datasets. DataFrames and SQL provide high-level APIs.",
    "Data Quality and Validation. Data profiling identifies data characteristics and anomalies. Validation rules ensure data meets requirements. Data lineage tracks transformations and dependencies.",
    "Database Technologies and Storage. Relational databases provide ACID guarantees. NoSQL databases offer flexibility and scalability. Time-series databases optimize for time-stamped data.",
    "Monitoring and Alerting Systems. System monitoring tracks health and performance metrics. Data quality monitoring detects anomalies and issues. Alerting systems notify teams of problems.",
    "API Design for Data Access. RESTful APIs provide programmatic data access. GraphQL queries enable flexible data retrieval. Version control ensures backward compatibility.",
    "Privacy and Data Governance. Data privacy protections prevent unauthorized access. Compliance with regulations like GDPR is mandatory. Access controls limit who can view sensitive data.",
    "Performance Optimization and Indexing. Database indexing accelerates query performance. Query optimization rewrites queries for efficiency. Caching reduces database load.",
    "Data Archival and Retention Policies. Archival strategies manage long-term data storage. Retention policies define data lifecycle. Compliance drives retention requirements.",
]

CLOUD_PAGES = [
    "Cloud Computing Models and Services. Infrastructure as a Service provides virtual computing resources. Platform as a Service offers development environments. Software as a Service delivers applications via internet.",
    "AWS Services and Ecosystem. Amazon EC2 provides scalable compute instances. S3 offers object storage at scale. RDS manages relational databases.",
    "Microsoft Azure Platform. Azure Virtual Machines provide flexible compute. Azure Storage handles various data types. Azure SQL Database manages relational data.",
    "Google Cloud Platform Services. Google Compute Engine provides virtual machines. Cloud Storage offers object storage. Cloud SQL manages relational databases.",
    "Containerization with Docker. Docker packages applications with dependencies. Containers provide lightweight isolation. Docker Registry stores and distributes images.",
    "Kubernetes Orchestration. Kubernetes automates container deployment and management. Pods wrap one or more containers. Services expose applications to traffic.",
    "Serverless Computing and Functions. Function as a Service eliminates server management. AWS Lambda executes functions on demand. Scaling occurs automatically.",
    "Storage Solutions and Databases. Object storage handles unstructured data. Block storage provides persistent volumes. Managed databases remove operational overhead.",
    "Networking and Load Balancing. Virtual networks isolate cloud resources. Load balancers distribute traffic. CDNs accelerate content delivery.",
    "Security and Identity Management. IAM controls who can access resources. Encryption protects data in transit and at rest. VPCs provide network isolation.",
    "Monitoring and Observability. CloudWatch monitors AWS resources. Stackdriver provides Google Cloud monitoring. Application Performance Monitoring tools track performance.",
    "Cost Optimization and Management. Reserved instances reduce compute costs. Spot instances provide cheaper short-term capacity. Cost allocation tags track spending.",
]

CYBERSECURITY_PAGES = [
    "Cybersecurity Fundamentals and Threats. Cybersecurity protects digital assets from attacks. Threats include malware, phishing, and ransomware. Risk management identifies and mitigates vulnerabilities.",
    "Cryptography and Encryption. Symmetric encryption uses single key for encryption and decryption. Asymmetric encryption uses public and private keys. Hash functions provide one-way encryption.",
    "Authentication and Access Control. Passwords provide basic authentication. Multi-factor authentication requires multiple proof methods. Role-based access control limits permissions by role.",
    "Network Security and Firewalls. Firewalls filter traffic based on rules. Intrusion detection systems identify attacks. VPNs provide encrypted network tunnels.",
    "Application Security and Secure Coding. Input validation prevents injection attacks. Parameterized queries protect against SQL injection. Secure coding practices prevent vulnerabilities.",
    "Incident Response and Forensics. Incident response plans define procedures for attacks. Digital forensics collects evidence from systems. Root cause analysis identifies why incidents occurred.",
    "Vulnerability Management and Patching. Vulnerability scanning identifies security weaknesses. Penetration testing simulates real attacks. Patch management keeps systems updated.",
    "Cloud Security Considerations. Cloud providers offer security controls. Shared responsibility model defines responsibilities. Cloud security tools monitor cloud environments.",
    "Compliance and Regulations. GDPR regulates European data privacy. HIPAA protects healthcare data. PCI DSS secures payment card data.",
    "Zero Trust Security Model. Zero trust assumes no trust by default. Continuous verification occurs throughout sessions. Least privilege limits access to minimum necessary.",
    "Endpoint Security and Detection. Endpoint protection prevents malware on devices. EDR solutions detect and respond to threats. Mobile device management controls smartphones.",
    "Security Operations Centers. SOCs monitor security 24/7. SIEM systems aggregate security logs. Threat intelligence informs defenses.",
]

DevOps_PAGES = [
    "DevOps Culture and Principles. DevOps unifies development and operations. Automation reduces manual effort. Continuous improvement drives excellence.",
    "Version Control and Git. Git provides distributed version control. Branches enable parallel development. Merging integrates changes.",
    "Continuous Integration Practices. CI automatically builds and tests code. Build automation detects issues early. Automated testing prevents regressions.",
    "Continuous Deployment and Release. CD automates deployment to production. Blue-green deployments enable zero-downtime releases. Canary deployments test changes gradually.",
    "Infrastructure as Code. IaC treats infrastructure as code. Terraform defines infrastructure declaratively. CloudFormation automates AWS infrastructure.",
    "Configuration Management Tools. Ansible agentless configuration management. Puppet manages configurations declaratively. Chef uses recipes for configuration.",
    "Monitoring and Observability. Prometheus collects metrics. Grafana visualizes metrics. Elastic Stack provides log aggregation.",
    "Logging and Log Aggregation. Structured logging enables better analysis. Log aggregation centralizes logs. Log analysis identifies patterns.",
    "Performance and Load Testing. Load testing simulates realistic traffic. Stress testing finds breaking points. Performance profiling identifies bottlenecks.",
    "Disaster Recovery Planning. Backup strategies protect against data loss. Recovery time objectives define acceptable downtime. Disaster recovery drills test procedures.",
    "Documentation and Knowledge Sharing. Runbooks document procedures. Knowledge bases capture institutional knowledge. Wiki systems organize information.",
    "Team Communication and Tools. Slack enables team communication. Incident management tools coordinate responses. ChatOps automates tasks through chat.",
]

MICROSERVICES_PAGES = [
    "Microservices Architecture Overview. Microservices break applications into small independent services. Services communicate via APIs. Each service uses its own technology stack.",
    "Service Design and Domain-Driven Design. Domain-driven design aligns services with business domains. Bounded contexts define service boundaries. Aggregate roots manage consistency.",
    "API Gateway and Routing. API gateways provide single entry point. Routing directs requests to appropriate services. Rate limiting prevents abuse.",
    "Service Discovery and Registration. Service registry tracks available services. Health checks verify service availability. Load balancing distributes requests.",
    "Distributed Transactions and Consistency. ACID guarantees break across services. Saga pattern coordinates long-running transactions. Event sourcing captures state changes.",
    "Asynchronous Communication. Message queues decouple services. Event-driven architecture reacts to events. Publish-subscribe enables loose coupling.",
    "Containerization and Deployment. Containers package services consistently. Container registries store images. Deployment automation speeds releases.",
    "Service Mesh and Networking. Service mesh handles inter-service communication. Istio provides traffic management. Circuit breakers prevent cascading failures.",
    "Observability in Distributed Systems. Distributed tracing tracks requests. Metrics reveal service performance. Logs capture operational events.",
    "Resilience Patterns. Retry logic handles transient failures. Timeouts prevent hanging requests. Fallbacks provide degraded functionality.",
    "Data Management in Microservices. Database per service enforces autonomy. Data consistency challenges require new patterns. Event-driven synchronization addresses consistency.",
    "Security in Microservices. Service-to-service authentication ensures secure communication. API tokens provide access control. Encryption protects data between services.",
]

DATABASES_PAGES = [
    "Relational Database Fundamentals. Tables organize data with rows and columns. Schemas define structure and constraints. Primary keys uniquely identify rows.",
    "SQL Query Language and Joins. SELECT retrieves data. WHERE filters results. JOINs combine data from tables.",
    "Indexing and Query Optimization. Indexes speed up queries. Query plans show how databases execute queries. Statistics guide optimization decisions.",
    "Transaction Processing and ACID. Atomicity ensures all-or-nothing execution. Consistency maintains data integrity. Isolation prevents interference between transactions.",
    "NoSQL Databases and Key-Value Stores. MongoDB stores documents. Redis provides fast in-memory storage. DynamoDB offers serverless NoSQL.",
    "Document Databases. JSON documents store flexible data. Collections group related documents. Queries support nested document access.",
    "Graph Databases and Relationships. Nodes represent entities. Edges represent relationships. Traversals navigate graph structure.",
    "Time-Series Databases. InfluxDB optimizes for time-stamped data. Data retention policies manage storage. Downsampling reduces data volume.",
    "Search Engines and Full-Text Search. Elasticsearch provides full-text search. Lucene powers search engines. Inverted indexes enable fast searching.",
    "Data Replication and Consistency. Master-slave replication provides redundancy. Master-master replication enables active-active. Consistency models balance availability and consistency.",
    "Sharding and Partitioning. Sharding distributes data across nodes. Partition keys determine shard location. Rebalancing handles node failures.",
    "Backup and Recovery Strategies. Snapshots capture point-in-time state. WAL ensures durability. Recovery procedures restore from backups.",
]

# Map titles to content pages
CONTENT_MAPPING = {
    "sample_document_01.pdf": ("Machine Learning Fundamentals", ML_PAGES),
    "sample_document_02.pdf": ("Natural Language Processing", NLP_PAGES),
    "sample_document_03.pdf": ("Deep Learning Architecture", DEEP_LEARNING_PAGES),
    "sample_document_04.pdf": ("Data Engineering Practices", DATA_ENGINEERING_PAGES),
    "sample_document_05.pdf": ("Cloud Computing Services", CLOUD_PAGES),
    "sample_document_06.pdf": ("Cybersecurity Essentials", CYBERSECURITY_PAGES),
    "sample_document_07.pdf": ("DevOps and Continuous Integration", DevOps_PAGES),
    "sample_document_08.pdf": ("Microservices Architecture", MICROSERVICES_PAGES),
    "sample_document_09.pdf": ("Database Technologies", DATABASES_PAGES),
    "sample_document_10.pdf": ("Artificial Intelligence Overview", AI_PAGES),
    "sample_document_11.pdf": ("Cloud Computing Services", CLOUD_PAGES),
    "sample_document_12.pdf": ("Deep Learning Architecture", DEEP_LEARNING_PAGES),
}

def generate_pdf(filename, title, pages_content):
    filepath = PDF_DIR / filename
    pdf = FPDF()
    
    for page_num, content in enumerate(pages_content, start=1):
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 14)
        pdf.cell(0, 8, title, new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.set_font("Helvetica", "", 10)
        pdf.cell(0, 4, f"Page {page_num}", new_x="LMARGIN", new_y="NEXT", align="C")
        pdf.ln(3)
        
        words = content.split()
        current_line = ""
        for word in words:
            test_line = current_line + " " + word if current_line else word
            if pdf.get_string_width(test_line) > 180:
                if current_line:
                    pdf.cell(0, 4, current_line, new_x="LMARGIN", new_y="NEXT")
                current_line = word
            else:
                current_line = test_line
        if current_line:
            pdf.cell(0, 4, current_line, new_x="LMARGIN", new_y="NEXT")
    
    pdf.output(str(filepath))
    print(f"Generated {filepath} with {len(pages_content)} unique pages")

# Generate PDFs with unique content per page from CONTENT_MAPPING
for filename, (title, pages_content) in CONTENT_MAPPING.items():
    generate_pdf(filename, title, pages_content)

print(f"\nGenerated 12 PDFs with unique content on each page!")
