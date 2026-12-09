### Product Comparison Graph

**Use Case:** A shopper names two products they are choosing between and what
they will use them for. The graph compares them.

**Specialist Node 1 - `compare_price_and_value`**
- Compare price, offers, and long-term value for money.

**Specialist Node 2 - `compare_features`**
- Compare the features that matter for the user's stated use.

**Specialist Node 3 - `compare_reliability_and_support`**
- Compare build quality, warranty, and after-sales service.

**Decision Node:** Decide whether there is a clear winner or it is a close call.

**Final Nodes:** `clear_winner_recommendation` and `detailed_tradeoff_report`.

---

```text
     |
    +---> compare_price_and_value --------+
    |                               |
    +---> compare_features ------+------>  
    |                               |         |
    +---> compare_reliabilit ---------+    (conditional)
                                          /          \
                                    Winner?         Close All?
                                      |               |
                             Recommendation   Detailed Report
                                      |               |
                                     END             END
```

---

repo contains:

- Your LangGraph `.py` file
- A `requirements.txt`
- A `.env.example` file
- A `.gitignore`
- A `README.md` explaining what your graph does and how to run it

Never commit your real `.env` file or API key.

---

