# Sticky Notes design

## Use cases
```mermaid
flowchart LR
 U[Board user] --- A([Create note])
 U --- B([Browse and search])
 U --- C([Edit note])
 C --> D([Complete or reopen])
 U --- E([Delete note])
 E --> F([Confirm or cancel])
```

## Save sequence
```mermaid
sequenceDiagram
 actor User
 User->>Editor: Submit title, content and status
 Editor->>Editor: Validate Django model form
 alt Invalid
 Editor-->>User: Redisplay fields and errors
 else Valid
 Editor->>Note: Insert or update
 Note->>SQLite: Persist row
 Editor-->>User: Redirect to board
 User->>Board: GET /
 Board->>Note: Query ordered notes
 Board-->>User: Render updated cards
 end
```

## Classes
```mermaid
classDiagram
 class Note {
   int id
   string title
   string content
   bool done
   datetime updated
 }
 class Board {
   get_queryset()
 }
 Editor <|-- Add
 Editor <|-- Edit
 CreateView <|-- Add
 UpdateView <|-- Edit
 ListView <|-- Board
 DeleteView <|-- Remove
 Editor --> Note : validates
 Board --> Note : queries
 Remove --> Note : deletes
```
