# Loan Decision Logic

## Overview

This document details the decision rules, algorithms, and risk scoring mechanisms used in the Agentic AI Loan Approval System.

---

## Decision Classification

### Three-Tier Classification System

```
┌─────────────────────────────┐
│    Loan Application         │
└────────────┬────────────────┘
             │
       ┌─────┴─────┐
       │            │
       ↓            ↓
   APPROVE      REVIEW
    ├─→ ✓         └─→ Manual Assessment
    │              Required
    └─→ Auto-grant
       issued

       REJECT
       └─→ ✗ Auto-denied
```

---

## Approval Rules

### Automatic Approval (APPROVE)

**ALL of the following must be TRUE:**

1. **Credit Score**: >= 750
   - Excellent credit history
   - Minimal default risk
   - Strong payment discipline

2. **Debt-to-Income (DTI)**: <= 0.35
   - Total monthly debt <= 35% of monthly income
   - Strong capacity to service new loan
   - Healthy financial situation

3. **Loan Amount Risk**: <= Medium
   - Loan-to-income ratio <= 1.5x annual income
   - Reasonable debt burden

**Example:**
```
Applicant: John Doe
- Credit Score: 780 ✓
- Monthly Income: $6,250
- Total Monthly Debt: $2,000
- DTI: 0.32 (32%) ✓
- Loan Amount: $300,000 (4.8x annual) 
- Loan Amount Risk: Medium ✓

Decision: APPROVE ✓
```

---

## Review Rules

### Manual Review (REVIEW)

**If ANY of the following is TRUE:**

1. **Credit Score**: Between 650-749
   - Fair credit history
   - Some negative marks but manageable
   - Requires verification

2. **Debt-to-Income (DTI)**: Between 0.35-0.5
   - Moderate debt burden
   - At edge of healthy range
   - Warrants closer inspection

3. **Loan Amount Risk**: High
   - Loan amount exceeds 1.5x annual income
   - Higher leverage
   - Needs income verification

4. **Employment Risk**: High
   - Self-employed or contract work
   - Volatile income patterns
   - Needs income documentation

5. **Anomalies**: Any detected anomalies
   - Inconsistent data
   - Pattern mismatches
   - Unusual profile

**Example 1 (Credit Score):**
```
Applicant: Jane Smith
- Credit Score: 710 (Fair) ✓ REVIEW TRIGGER
- DTI: 0.32 (Good)
- Loan Amount Risk: Low
- Employment: Salaried (Low Risk)

Decision: REVIEW (Credit needs verification)
```

**Example 2 (High DTI):**
```
Applicant: Mike Johnson
- Credit Score: 760 (Good)
- DTI: 0.42 (42%) ✓ REVIEW TRIGGER
- Loan Amount Risk: Medium
- Employment: Salaried

Decision: REVIEW (DTI at upper limit)
```

**Example 3 (High Loan Amount):**
```
Applicant: Sarah Lee
- Credit Score: 700 (Fair)
- DTI: 0.38 (Good)
- Loan Amount: $500,000 (8x annual income) ✓ REVIEW TRIGGER
- Employment: Salaried

Decision: REVIEW (Loan amount requires assessment)
```

---

## Rejection Rules

### Automatic Rejection (REJECT)

**If ANY of the following is TRUE:**

1. **Credit Score**: < 600
   - Poor credit history
   - Multiple defaults/charge-offs
   - Very high default risk
   - **Reason**: Too risky to approve without major intervention

2. **Debt-to-Income (DTI)**: > 0.6
   - Debt exceeds 60% of income
   - Unable to service additional debt
   - Financial distress indicators
   - **Reason**: Insufficient repayment capacity

3. **Critical Anomalies**: Major inconsistencies
   - Suspicious data patterns
   - Fraud indicators
   - Income-debt mismatch
   - **Reason**: Risk factors too severe

4. **Employment Status**: Unemployed
   - No active income source
   - Unable to service loan
   - Critical risk
   - **Reason**: No income to repay

**Example 1 (Low Credit):**
```
Applicant: Alex Brown
- Credit Score: 520 ✓ REJECT TRIGGER
- DTI: 0.45
- Loan Amount Risk: Medium
- Employment: Salaried

Decision: REJECT (Credit score too low)
Reason: Credit score 520 indicates high default risk
```

**Example 2 (High DTI):**
```
Applicant: Bob Wilson
- Credit Score: 700
- DTI: 0.68 (68%) ✓ REJECT TRIGGER
- Loan Amount Risk: High
- Employment: Salaried

Decision: REJECT (DTI exceeds maximum)
Reason: Monthly debt exceeds 60% of income
```

**Example 3 (Unemployed):**
```
Applicant: Carol Davis
- Credit Score: 650
- DTI: N/A (no income) ✓ REJECT TRIGGER
- Employment: Unemployed
- Loan Amount: $200,000

Decision: REJECT (No income source)
Reason: Unemployed applicant cannot service debt
```

---

## Risk Scoring Algorithm

### Overall Risk Score

The system calculates a **0-10 scale risk score**:

```
Risk Score = (DTI_Weight × DTI_Score) + 
             (Credit_Weight × Credit_Score) + 
             (Loan_Weight × Loan_Score)

Where:
- DTI_Weight = 0.40 (40% of score)
- Credit_Weight = 0.30 (30% of score)
- Loan_Weight = 0.30 (30% of score)
```

### Component Scores

#### DTI Score (0-10)
```
DTI Ratio          DTI Score
≤ 0.25             0 (Very Low Risk)
0.25 - 0.35        2 (Low Risk)
0.35 - 0.45        4 (Medium Risk)
0.45 - 0.55        6 (Medium-High Risk)
0.55 - 0.65        8 (High Risk)
> 0.65             10 (Very High Risk)
```

#### Credit Score Risk (0-10)
```
Credit Score       Risk Score
≥ 800              0 (Excellent)
750-799            1 (Very Good)
700-749            3 (Good)
650-699            5 (Fair)
600-649            7 (Poor)
< 600              10 (Very Poor)
```

#### Loan Amount Risk (0-10)
```
Loan/Income Ratio  Risk Score
≤ 1.0x             0 (Low)
1.0 - 1.5x         2 (Low)
1.5 - 2.0x         4 (Medium)
2.0 - 3.0x         6 (Medium-High)
3.0 - 4.0x         8 (High)
> 4.0x             10 (Very High)
```

### Example Risk Score Calculation

**Applicant: Tom Harris**
- Credit Score: 720 → Credit Risk Score: 3
- DTI: 0.42 → DTI Risk Score: 4
- Loan/Income: 3.5x → Loan Risk Score: 8

```
Risk Score = (0.40 × 4) + (0.30 × 3) + (0.30 × 8)
           = 1.60 + 0.90 + 2.40
           = 4.90 (Medium Risk)
```

**Interpretation:**
- Score 0-3: Low Risk (APPROVE likely)
- Score 3-6: Medium Risk (REVIEW likely)
- Score 6-10: High Risk (REJECT likely)

---

## Income Stability Scoring

### Income Stability Score (0-10)

Evaluated by Employment Type:

```
Employment Type        Stability Score   Risk Category
Salaried              8.5-9.5           Low Risk
Government/Public     9.0-9.5           Very Low Risk
Contract              5.0-7.0           Medium-High Risk
Self-Employed         4.0-6.0           High Risk
Freelance             3.0-5.0           High Risk
Gig Economy           2.0-4.0           Very High Risk
Unemployed            0                 Critical Risk
Retired (with income) 6.0-8.0           Medium Risk
```

---

## Risk Categorization

### Credit Score Risk Levels

```
Risk Level      Score Range    Characteristics
Low             700-850        Excellent payment history
Medium          650-699        Some negative marks
High            600-649        Multiple late payments
Critical        < 600          Defaults/charge-offs
```

### Loan Amount Risk Levels

```
Risk Level      Ratio           Debt Service Risk
Low             ≤ 1.0x          Strong capacity
Medium          1.0-1.5x        Adequate capacity
High            1.5-2.5x        Tight capacity
Critical        > 2.5x          Insufficient capacity
```

### Debt-to-Income Risk Levels

```
Risk Level      DTI Range       Repayment Capacity
Low             ≤ 0.35          Excellent
Medium          0.35-0.50       Good
High            0.50-0.60       Concerning
Critical        > 0.60          Severe
```

---

## Decision Thresholds

### Critical Thresholds

| Threshold | Value | Implication |
|-----------|-------|-------------|
| Min Credit Score (Reject) | 600 | Automatic denial |
| Max DTI (Reject) | 0.60 | Insufficient repayment capacity |
| Min Credit Score (Review) | 650 | Requires assessment |
| Max DTI (Approve) | 0.35 | Strong financial health |
| Min Credit Score (Approve) | 750 | Excellent credit |
| Max Loan/Income (Approve) | 1.5x | Reasonable debt burden |

---

## Anomaly Detection

### Anomalies Checked

1. **Income-Debt Mismatch**
   - Monthly debt > monthly income (DTI > 1.0)
   - Mathematically impossible to repay

2. **Inconsistent Employment Data**
   - Self-employed claiming salaried income
   - Unemployed with high income
   - Gaps in employment history

3. **Age-Based Anomalies**
   - Very young applicant with high debt
   - Elderly applicant with long tenure loan

4. **Loan-Income Mismatch**
   - Loan 10x+ annual income (extreme)
   - Unrealistic repayment expectations

5. **Credit-Behavior Mismatch**
   - Excellent credit but high existing debt
   - Poor credit but minimal liabilities

---

## Confidence Level Calculation

### Confidence Score (0-1)

```
Base Confidence = 0.5

Adjustments:
+ 0.15  if all factors align
+ 0.10  if credit score available
+ 0.10  if employment verified
- 0.10  if anomalies detected
- 0.15  if data incomplete

Confidence = MIN(0, MAX(1, Base + Adjustments))
```

### Confidence Interpretation

```
Confidence Range    Meaning
0.90-1.00          Very High (95%+ sure)
0.75-0.89          High (75% sure)
0.50-0.74          Medium (50% sure)
0.25-0.49          Low (needs verification)
< 0.25             Very Low (insufficient data)
```

---

## Decision Modification Factors

### Positive Factors (Reduce Risk)
- Longer employment tenure (2+ years)
- Stable income history
- No recent late payments
- Existing customer with good history
- Co-signer available
- Collateral offered

### Negative Factors (Increase Risk)
- Recent job change (< 3 months)
- History of late payments
- Recent bankruptcy (< 2 years)
- Recent credit inquiries (> 5 in 6 months)
- Multiple delinquencies
- Active collections

---

## Override Rules (Manual Review)

### When to Escalate to Manual Review

1. **Borderline Cases**
   - Risk score 4.5-5.5 (right at REVIEW threshold)
   - Conflicting signals (high credit, high DTI)

2. **Special Circumstances**
   - Recently divorced with income impact
   - Medical debt from health crisis
   - Mortgage in forbearance

3. **Data Quality Issues**
   - Incomplete application
   - Conflicting information
   - Missing verification documents

---

## Examples Across All Tiers

### APPROVE Examples

**Example 1: Strong Profile**
```
Credit: 780, DTI: 0.28, Loan: 3.5x income, Employed: Salaried
Risk Score: 2.1 → APPROVE
Rationale: Excellent credit, low debt burden, stable employment
```

**Example 2: Good Profile**
```
Credit: 750, DTI: 0.32, Loan: 4.0x income, Employed: Government
Risk Score: 2.8 → APPROVE
Rationale: Meets all approval criteria
```

### REVIEW Examples

**Example 3: Fair Credit**
```
Credit: 695, DTI: 0.38, Loan: 3.0x income, Employed: Salaried
Risk Score: 5.2 → REVIEW
Rationale: Credit below 700, DTI above 0.35
Recommendation: Verify income, review credit history
```

**Example 4: High DTI**
```
Credit: 720, DTI: 0.48, Loan: 2.5x income, Employed: Salaried
Risk Score: 5.8 → REVIEW
Rationale: DTI in review threshold
Recommendation: Assess monthly budget, debt servicing ability
```

**Example 5: Self-Employed**
```
Credit: 710, DTI: 0.35, Loan: 3.0x income, Employed: Self-Employed
Risk Score: 5.5 → REVIEW
Rationale: Income stability concerns with self-employment
Recommendation: Request tax returns, business financials
```

### REJECT Examples

**Example 6: Poor Credit**
```
Credit: 550, DTI: 0.55, Loan: 4.0x income
Risk Score: 8.9 → REJECT
Rationale: Credit score 550 < 600 threshold
Recommendation: Decline without further review
```

**Example 7: High DTI**
```
Credit: 680, DTI: 0.68, Loan: 5.0x income
Risk Score: 9.1 → REJECT
Rationale: DTI > 0.60 hard limit
Recommendation: Decline; suggest reducing debt or increasing income
```

**Example 8: Unemployed**
```
Credit: 700, DTI: N/A (no income), Loan: $300,000
Risk Score: 10.0 → REJECT
Rationale: No active income source
Recommendation: Reapply when employed
```

---

## Audit & Compliance

### Decision Logging

Every decision is logged with:
1. All input values
2. Calculated scores (Risk, Confidence, Stability)
3. Decision rules applied
4. Final classification
5. Explanation provided
6. Timestamp and Case ID

### Explanation Transparency

Every decision includes:
- **Why**: Primary reason for decision
- **What**: Key decision factors
- **How**: Calculation methodology
- **When**: Timestamp of decision
- **Who**: System/Agent that decided

---

## Future Enhancements

- Machine learning-based scoring
- Historical performance tracking
- Portfolio risk assessment
- Segment-based thresholds
- Dynamic threshold adjustment
- Behavioral pattern analysis

---

**Last Updated**: 2026-06-21  
**Decision Logic Version**: 1.0.0
