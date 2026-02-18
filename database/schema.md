# MongoDB Schema

## Database: `resume_analyzer`

### Collections

#### `users`
| Field          | Type     | Description                    |
|----------------|----------|--------------------------------|
| _id            | ObjectId | Auto-generated                 |
| email          | string   | Unique, lowercase              |
| password_hash  | string   | Bcrypt hash                    |
| name           | string   | Display name                   |
| role           | string   | `user` \| `admin`              |
| created_at     | datetime | UTC                            |

**Indexes:** `email` (unique), `created_at`

---

#### `analyses`
| Field       | Type     | Description           |
|-------------|----------|-----------------------|
| _id         | ObjectId | Auto-generated        |
| user_id     | string   | Reference to user id  |
| resume_text | string   | Truncated to 50k      |
| job_text    | string   | Truncated to 50k      |
| result      | object   | Full analysis result  |
| created_at  | datetime | UTC                   |

**Indexes:** `(user_id, created_at)`

---

#### `skills`
| Field    | Type   | Description        |
|----------|--------|--------------------|
| _id      | ObjectId | Auto-generated   |
| name     | string | Skill name (unique) |
| category | string | e.g. programming, soft |

**Indexes:** `name` (unique)

---

#### `job_roles`
| Field  | Type     | Description          |
|--------|----------|----------------------|
| _id    | ObjectId | Auto-generated       |
| title  | string   | Role title (unique)  |
| skills | array    | List of skill names  |

**Indexes:** `title` (unique)
