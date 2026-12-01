-- Очищенная аналитическая витрина (Этап 2)
CREATE TABLE dbo.mart_telco_churn (
    customerID           VARCHAR(50)   PRIMARY KEY,
    gender               VARCHAR(20),
    SeniorCitizen        INT,
    Partner              VARCHAR(10),
    Dependents           VARCHAR(10),
    tenure               INT,
    PhoneService         VARCHAR(10),
    MultipleLines        VARCHAR(30),
    InternetService      VARCHAR(30),
    OnlineSecurity       VARCHAR(30),
    OnlineBackup         VARCHAR(30),
    DeviceProtection     VARCHAR(30),
    TechSupport          VARCHAR(30),
    StreamingTV          VARCHAR(30),
    StreamingMovies      VARCHAR(30),
    Contract_std         VARCHAR(30),
    PaperlessBilling     VARCHAR(10),
    PaymentMethod        VARCHAR(50),
    MonthlyCharges_clean FLOAT,
    TotalCharges_clean   FLOAT,
    Churn                VARCHAR(10)
);

-- Продакшн-витрина скоринга и ИИ-рекомендаций для CRM (Этап 5)
CREATE TABLE dbo.scoring_recommendations (
    customerID            VARCHAR(50),
    gender                VARCHAR(20),
    tenure                INT,
    InternetService       VARCHAR(30),
    Contract_std          VARCHAR(30),
    MonthlyCharges_clean  FLOAT,
    TotalCharges_clean    FLOAT,
    Churn                 VARCHAR(10),
    Churn_predicted       VARCHAR(10),
    PredictionEvent       BIT,
    PredictionProbability FLOAT,
    AI_Recommendation     NVARCHAR(MAX)
);