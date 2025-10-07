# Week 6: Building Your Custom API Layer with FastAPI

**Due: Tuesday, October 15 @ 4:00 PM**

## Overview

Now that you have a Supabase database with tables, RLS policies, and sample data, it's time to build a **custom API layer** using FastAPI. This API will sit between your database and any future applications (web, mobile, etc.), providing a logical layer for validation, business rules, and clean interfaces.

**Key Question:** If Supabase already gives me an API, why build a custom one?

**Short Answer:** Your custom API adds validation, enforces business logic, transforms data, and hides database complexity—creating a proper application layer that Supabase's auto-generated endpoints can't provide.

---

## Important: Build for YOUR Project

**The course scheduling example in this document is just a reference.** You should:

- **Build endpoints for YOUR existing database schema**
- **Add business rules specific to YOUR application domain**
- **Create validation that protects YOUR data integrity**
- **Don't just copy the course scheduling example**

Think about: What logical operations does your application need? What rules should be enforced? What makes sense for your users?

---

## Assignment Structure

This assignment has three parts:

**Part A (30 min):** Explore what Supabase's auto-generated API gives you for free, and identify its limitations for YOUR project.

**Part B (2-3 hours):** Build a FastAPI application that adds a logical layer on top of your database, implementing validation and business rules specific to your domain.

**Part C (30 min):** Document your API comprehensively so others (and future you) can understand and use it.

---

## Part A: Understanding What You Already Have (30 minutes)

From Week 5, you should have:
- Supabase database with tables
- Schema (primary keys, foreign keys, constraints)
- RLS policies configured
- Sample/seed data populated
- Working Supabase credentials (.env file)

### Step 1: Test Supabase's Auto-Generated API

Supabase automatically creates REST endpoints for every table. Before building custom endpoints, understand what you get for free.

**Your Supabase auto-generated API:**
```
https://[YOUR-PROJECT-REF].supabase.co/rest/v1/[table_name]
```

### Step 2: Explore Supabase's Capabilities

Test what Supabase gives you for free **on YOUR tables**. You can use curl, Postman, or even Python to try these:

```bash
# Get all records from YOUR main table
GET /rest/v1/[your_table]?select=*

# Get with filter (adapt to your data)
GET /rest/v1/[your_table]?[your_column]=eq.[some_value]

# Get with join (test your foreign key relationships)
GET /rest/v1/[your_table]?select=*,[related_table](columns)

# Insert a record (test RLS)
POST /rest/v1/[your_table]
{
  "field1": "value1",
  "field2": "value2"
}
```

**Required Headers:**
```
apikey: [YOUR-ANON-KEY]
Authorization: Bearer [YOUR-ANON-KEY]
Content-Type: application/json
```

**What to notice:**
- Basic CRUD works great
- Filtering and joins are powerful
- Can't enforce complex business rules (e.g., "check inventory before purchase")
- Can't do multi-step operations atomically
- Can't transform or calculate data before responding

---

## Part B: Build Your Custom API Layer (2-3 hours)

Now build a FastAPI layer on top of your existing database that adds validation and business logic.

### Project Structure

Your backend structure will vary based on your project type:

**Examples:**
- **Game backend:** Might have `game_server.py` with FastAPI routes for player actions, leaderboards, matchmaking
- **Trading app:** Could be `trading_api.py` with endpoints for portfolio management, trade execution, market data
- **Content automation:** Perhaps `content_api.py` with endpoints for post generation, scheduling, analytics
- **Research validator:** Maybe `validator_api.py` with endpoints for paper submission, validation workflows, results

**Common elements regardless of structure:**
- FastAPI application file(s)
- `requirements.txt` with dependencies
- `.env` for credentials (from Week 5)
- API documentation in README

### Step 1: Set Up Your FastAPI Environment

**requirements.txt:**
```
fastapi
uvicorn[standard]
supabase
python-dotenv
pydantic
```

**Install:**
```bash
# Create virtual environment (if you don't have one)
python -m venv venv

# Activate it
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**Use Your Existing .env:**
You should already have this from Week 5:
```bash
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key-here
```

### Step 2: Implement Your API

Your FastAPI application should demonstrate these concepts **adapted to YOUR project**:

#### 1. **Input Validation with Pydantic**

Example from course scheduling (adapt for your domain):
```python
class CourseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    code: str = Field(..., min_length=1, max_length=20)
    credits: int = Field(default=3, ge=1, le=6)
    max_enrollment: int = Field(default=30, ge=1)
```

**examples:**
- **You are making a game:** Player levels must be positive, valid game modes, score validation
- **A trading app?:** Positive trade amounts, valid ticker symbols, price ranges
- **AI content for social media doomscrolling?:** Character limits, valid URLs, scheduled times in future
- **validating research:** Valid paper formats, author info required, citation formatting

This prevents invalid data from ever reaching your database, it's easy to change (DB checks are arcane and hard to debug too).

#### 2. **Business Logic**

Example from the course scheduling system:
```python
@app.post("/enrollments")
def enroll_student(enrollment: EnrollmentCreate):
    # Check if course is full (business rule)
    course = supabase.table("courses").select("max_enrollment").eq("id", enrollment.course_id).execute()

    enrollment_count = supabase.table("enrollments").select("id", count="exact").eq("course_id", enrollment.course_id).execute()

    if enrollment_count.count >= course.data[0]["max_enrollment"]:
        raise HTTPException(status_code=400, detail="Course is full")

    # Proceed with enrollment
    result = supabase.table("enrollments").insert(enrollment.dict()).execute()
    return result.data[0]
```

**Examples of biz logic ideas:**
- **Game:** Check player level requirements before allowing actions, validate matchmaking rules
- **robinhood:** Check portfolio balance before trades, apply trading hours restrictions, calculate gains/losses
- **sora 2:** Rate limit post generation, check content against guidelines, schedule conflicts
- **auto-researcher?:** Check paper against plagiarism rules, validate citation formats, workflow state transitions

The key is: **What rules does YOUR application need that go beyond simple database operations?**

#### 3. **Error Handling**

Always use proper HTTP status codes - the LLM will do this for you in its sleep:
- `200` - Success
- `201` - Created
- `204` - No content (for deletes)
- `400` - Bad request (validation or business logic error)
- `404` - Not found
- `500` - Server error

### Required Endpoints

Design endpoints that make sense for YOUR project. At minimum:

**Core CRUD (for your main entities):**
- `POST /[your-entity]` - Create with validation
- `GET /[your-entity]` - List all (consider filters that make sense for your domain)
- `GET /[your-entity]/{id}` - Get one
- `PUT /[your-entity]/{id}` - Update (optional)
- `DELETE /[your-entity]/{id}` - Delete (optional)

**Business Logic Endpoint (at least ONE):**
Create an endpoint that enforces a rule specific to your application domain. This should be something that:
- Can't be done with Supabase's auto-generated API alone
- Makes sense for your application's functionality
- Protects data integrity or enforces business constraints

**Examples by domain:**
- **Game:** `POST /matches` that validates player levels, checks matchmaking rules, creates game sessions
- **Trading app:** `POST /trades` that checks portfolio balance, validates market hours, executes atomically
- **Content automation:** `POST /posts/generate` that checks rate limits, validates against guidelines, schedules posts
- **Research validator:** `POST /papers/validate` that runs plagiarism checks, validates citations, updates workflow state

### Step 3: Test Your API

Test your API using FastAPI's built-in interactive documentation:

1. Run your server: `uvicorn main:app --reload`
2. Open the docs: Visit http://localhost:8000/docs
3. Test each endpoint:
   - Success cases - Valid requests that work
   - Validation errors - Test Pydantic validation (e.g., negative prices, invalid formats)
   - Business logic errors - Test your custom rules (e.g., booking conflicts, inventory checks)
   - Not found errors - Request non-existent resources

FastAPI's `/docs` page automatically shows all endpoints with "Try it out" buttons for testing.

---

## Part C: Documentation

### README.md

Your README should include:

1. **Project Overview** - What does your API do?
2. **Why Custom API?** - What value does it add over Supabase direct API?
3. **Setup Instructions** - How to run it locally
4. **API Endpoints** - List your endpoints with examples
5. **Business Logic** - Key rules your API enforces

**Template:**

```markdown
# [Your Project Name] - API

## Overview
[Brief description of your project and what the API provides]

## Database (from Week 5)
This API connects to a Supabase PostgreSQL database with the following main tables:
- **[table1]**: [Brief description]
- **[table2]**: [Brief description]
- **[table3]**: [Brief description]

See `schema.sql` for complete database schema and `seed_data.sql` for sample data.

## Why a Custom API Layer?
While Supabase provides auto-generated REST endpoints, this custom FastAPI layer adds:
- **[Your specific business rules]** - e.g., "Prevents double-booking by checking reservation conflicts"
- **[Your validation requirements]** - e.g., "Ensures prices are positive and quantities in stock"
- **[Any data transformations]** - e.g., "Automatically calculates totals and applies discounts"

**Key Point:** This API acts as a logical layer that enforces application-specific rules that can't be handled by database constraints or Supabase's auto-generated API alone.

## Setup Instructions

### Prerequisites
- Python 3.10+
- Supabase project (from Week 5) with schema and seed data

### Installation
1. Clone this repository
2. Create virtual environment: `python -m venv venv`
3. Activate: `source venv/bin/activate` (Windows: `venv\Scripts\activate`)
4. Install dependencies: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and add your Supabase credentials

### Running the API
```bash
uvicorn main:app --reload
```

The API will be available at:
- **Base URL**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs ← Use this to test!
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## API Endpoints

### [Entity Name]
- `GET /[entity]` - Get all [entities] with optional filters
- `GET /[entity]/{id}` - Get specific [entity] by ID
- `POST /[entity]` - Create new [entity] (with validation)
- `PUT /[entity]/{id}` - Update [entity]
- `DELETE /[entity]/{id}` - Delete [entity]

### [Business Logic Endpoint]
- `POST /[special-operation]` - [Description of what this does and what rules it enforces]

### Example Requests

**Create a [entity]:**
```bash
curl -X POST "http://localhost:8000/[entity]" \
  -H "Content-Type: application/json" \
  -d '{
    "field1": "value1",
    "field2": "value2"
  }'
```

Or use the interactive docs at http://localhost:8000/docs - just click "Try it out"!

## Business Logic Explanation

### [Your Key Business Rule]

**What it does:** [Explain the business rule clearly]

**Why it matters:** [Explain why this is important for your application]

**Why custom API needed:** [Explain why Supabase's auto-generated API couldn't handle this]

**Example:** "The booking endpoint checks for scheduling conflicts before creating a reservation. It queries all existing bookings for the same resource and time range, ensuring no overlaps. This requires custom logic to compare time ranges across multiple database records, which can't be done with Supabase's direct API or simple database constraints."

### Additional Validation

[List other validation or business rules your API enforces]
- "All prices must be positive and have exactly 2 decimal places"
- "User emails are validated with regex and checked for duplicates"
- "Event dates must be in the future for new bookings"
- [Your specific rules]

## Testing Your API

1. Start the server: `uvicorn main:app --reload`
2. Open http://localhost:8000/docs in your browser
3. Click any endpoint, then "Try it out" to test it
4. Test success cases, validation errors, business logic, and error handling

## Database Schema (from Week 5)

[Link to or briefly describe your schema]

**Main Tables:**
- `[table1]` - [description with key columns]
- `[table2]` - [description with key columns]

**Key Relationships:**
- [table1] has many [table2]
- [etc.]

See `schema.sql` for complete DDL.

## Project Structure

```
.
├── main.py              # FastAPI application with all routes
├── requirements.txt     # Python dependencies
├── schema.sql           # Database schema (from Week 5)
├── seed_data.sql        # Sample data (from Week 5)
├── .env.example         # Environment variables template
├── .env                 # Your credentials (NOT in git!)
└── README.md            # This file
```

## Next Steps

[Optional: What features you'd add next, or how this will integrate with a frontend]
```

---

## Evaluation Criteria

### API Implementation (50%)
- Built for YOUR project domain (not copying course scheduling)
- Pydantic models with validation relevant to your data
- At least ONE meaningful business logic endpoint
- Proper HTTP status codes and error handling
- Working connection to your Supabase database

### Documentation (30%)
- Clear README with setup instructions
- Endpoints documented with examples
- Explanation of WHY custom API was needed
- Business logic explained

### Business Logic & Understanding (20%)
- API adds clear value beyond Supabase's auto-generated endpoints
- Can articulate when to use direct Supabase vs. custom API
- Business rules make sense for your application

**Note:** We're evaluating whether you understand WHY and WHEN to build a custom API layer. Your API should solve real problems for YOUR application.

---

## Submission Requirements

**Your existing backend GitHub repository** should now include:
- FastAPI application (e.g., `main.py`, `api.py`, or however you've structured it)
- `requirements.txt` with FastAPI dependencies added
- `.env.example` - Template (NOT your actual .env!)
- Updated `README.md` documenting your API
- `.gitignore` - Must include `.env` and `venv/`

**Note:** Your backend structure will vary based on your project type (game server, trading bot, content automation, research validation, etc.). The key is that you have a custom API layer between your database and your application logic.

**Submit:** GitHub repository URL via icerynk

**Security:** Do NOT commit your `.env` file with actual credentials. You guys know this by now!

---

## Tips for Success

1. **Start Simple:** Get basic CRUD working first, then add business logic
2. **Think About Your Domain:** What makes sense for YOUR application? What rules matter?
3. **Use FastAPI Docs:** Visit `/docs` on your running server for automatic API documentation
4. **Test as You Go:** Don't wait until the end to create Postman tests
5. **Read Error Messages:** FastAPI gives helpful validation errors
6. **Compare APIs:** Notice the difference between Supabase direct and your custom layer
7. **Ask "Why Custom?":** If you can't explain why an endpoint needs custom logic, maybe it doesn't

## Common Pitfalls to Avoid

- Copying the course scheduling example without adapting to your project
- Committing your `.env` file with credentials
- Not validating input (just passing data straight through)
- Using incorrect HTTP status codes
- **No business logic** (API is just a pass-through - defeats the purpose!)
- Poor error messages
- Business logic that doesn't make sense for your application domain

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Supabase Python Client](https://supabase.com/docs/reference/python/introduction)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Postman Learning Center](https://learning.postman.com/)
- [HTTP Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)

---

## Optional Extensions

If you finish early because LLMs one-shot all of this with good guidance...

- Add pagination to list endpoints
- Implement search/filtering with query parameters
- Deploy your API to Railway or Render or Google Cloud or Amazing Web Services or...
- Create aggregation endpoints (statistics, reports)
- Add compound endpoints that combine multiple operations
- Basically feel free to keep working on the backend API as much as you'd like.
