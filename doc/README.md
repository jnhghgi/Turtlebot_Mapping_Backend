### How to start the Backend:
1. Clone the Repository
2. Install all the Requirements in the "requirements.txt" File
2. Define the API Key named "TURTLE_KEY" in the ".env" File
3. Run the "init_db.py" to initialize the Database with testdata
4. Finaly run the "main.py" File to start the Backend

### Database Structure
##### RM-Diagramm:
![RM](assets/ROS2_ER-Diagram.png)

### API Documentation
#### Turtlebot Mapping Backend API

State of commit b164ef9.
All endpoints except `/health` need the header `X-API-Key` with the value of `TURTLE_KEY`.

If no `X-API-Key` is given in the Header
**401: header `X-API-Key` missing**

```json
{
  "detail": "Not authenticated"
}
```

If the `X-API-Key` given in the header not maching up the the API-KEY in the ".env" 
**401: wrong API key**

```json
{
  "detail": "Invalid API Key"
}
```


## Health

### GET `/health`

**Request**

```bash
curl -X GET http://127.0.0.1:8000/health
```

**200: Success**

```json
{
  "success": true,
  "status_code": 200,
  "message": "Hello World\nBesuche /docs für die API"
}
```

## Robots

### GET `/robots/`

**Request**

```bash
curl -X GET http://127.0.0.1:8000/robots/ \
  -H "X-API-Key: your-key"
```


**200: Success**

```json
[
  {
    "name": "Turtlebot-01",
    "modell": "TurtleBot3 Burger",
    "id": 1
  }
]
```

### GET `/robots/{robot_id}`

**Request**

```bash
curl -X GET http://127.0.0.1:8000/robots/1 \
  -H "X-API-Key: your-key"
```

**404: ID does not exist**

```json
{
  "detail": "Eintrag in'Robot' mit ID '99'nicht gefunden."
}
```

**422: ID is not a number**

```json
{
  "detail": [
    {
      "type": "int_parsing",
      "loc": [
        "path",
        "robot_id"
      ],
      "msg": "Input should be a valid integer, unable to parse string as an integer",
      "input": "abc"
    }
  ]
}
```

**200: Success**

```json
{
  "name": "Turtlebot-01",
  "modell": "TurtleBot3 Burger",
  "id": 1
}
```

### POST `/robots/`

The response does not contain the new `id`.

**Request**

```bash
curl -X POST http://127.0.0.1:8000/robots/ \
  -H "X-API-Key: your-key" \
  -H "Content-Type: application/json" \
  -d '{"name": "Turtlebot-02", "modell": "TurtleBot3 Waffle"}'
```

**422: empty body, required fields missing**

```json
{
  "detail": [
    {
      "type": "missing",
      "loc": [
        "body",
        "name"
      ],
      "msg": "Field required",
      "input": {}
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "modell"
      ],
      "msg": "Field required",
      "input": {}
    }
  ]
}
```

**422: `name` has the wrong type**

```json
{
  "detail": [
    {
      "type": "string_type",
      "loc": [
        "body",
        "name"
      ],
      "msg": "Input should be a valid string",
      "input": [
        1
      ]
    }
  ]
}
```

**200: Success**

```json
{
  "name": "Turtlebot-02",
  "modell": "TurtleBot3 Waffle"
}
```

## Mapping sessions

### GET `/mapsession/`

**Request**

```bash
curl -X GET http://127.0.0.1:8000/mapsession/ \
  -H "X-API-Key: your-key"
```

**200: Success**

```json
[
  {
    "robot_id": 1,
    "startzeit": "2026-12-28",
    "endzeit": "2026-12-28",
    "status": "completed",
    "id": 1
  }
]
```

### GET `/mapsession/{id}`

**Request**

```bash
curl -X GET http://127.0.0.1:8000/mapsession/1 \
  -H "X-API-Key: your-key"
```

**404: ID does not exist**

```json
{
  "detail": "Eintrag in'Mapsession' mit ID '99'nicht gefunden."
}
```

**422: ID is not a number**

```json
{
  "detail": [
    {
      "type": "int_parsing",
      "loc": [
        "path",
        "id"
      ],
      "msg": "Input should be a valid integer, unable to parse string as an integer",
      "input": "abc"
    }
  ]
}
```

**200: Success**

```json
{
  "robot_id": 1,
  "startzeit": "2026-12-28",
  "endzeit": "2026-12-28",
  "status": "completed",
  "id": 1
}
```

### POST `/mapsession/`

The response does not contain the new `id`. `robot_id` is not checked for existence.

**Request**

```bash
curl -X POST http://127.0.0.1:8000/mapsession/ \
  -H "X-API-Key: your-key" \
  -H "Content-Type: application/json" \
  -d '{"robot_id": 1, "startzeit": "2026-12-28", "endzeit": "2026-12-28", "status": "running"}'
```

**422: empty body, required fields missing**

```json
{
  "detail": [
    {
      "type": "missing",
      "loc": [
        "body",
        "robot_id"
      ],
      "msg": "Field required",
      "input": {}
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "startzeit"
      ],
      "msg": "Field required",
      "input": {}
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "endzeit"
      ],
      "msg": "Field required",
      "input": {}
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "status"
      ],
      "msg": "Field required",
      "input": {}
    }
  ]
}
```

**422: `robot_id` has the wrong type**

```json
{
  "detail": [
    {
      "type": "int_type",
      "loc": [
        "body",
        "robot_id"
      ],
      "msg": "Input should be a valid integer",
      "input": [
        1
      ]
    }
  ]
}
```

**200: Success**

```json
{
  "robot_id": 1,
  "startzeit": "2026-12-28",
  "endzeit": "2026-12-28",
  "status": "running"
}
```

## Maps

`karte` is an occupancy grid with one signed byte per cell (-1 unknown, 0 to 100 occupancy), row by row. Responses encode it as URL-safe base64.

### GET `/maps/`

**Request**

```bash
curl -X GET http://127.0.0.1:8000/maps/ \
  -H "X-API-Key: your-key"
```

**200: Success**

```json
[
  {
    "mapsession_id": 1,
    "name": "Map_001",
    "methode": "SLAM",
    "width": 2,
    "height": 2,
    "ursprung": "x=-10.0, y=-10.0, theta=0.0",
    "karte": "_wAAZA==",
    "resolution": 0.05,
    "id": 1
  }
]
```

### GET `/maps/{id}`

**Request**

```bash
curl -X GET http://127.0.0.1:8000/maps/1 \
  -H "X-API-Key: your-key"
```

**404: ID does not exist**

```json
{
  "detail": "Eintrag in'Map' mit ID '99'nicht gefunden."
}
```

**422: ID is not a number**

```json
{
  "detail": [
    {
      "type": "int_parsing",
      "loc": [
        "path",
        "id"
      ],
      "msg": "Input should be a valid integer, unable to parse string as an integer",
      "input": "abc"
    }
  ]
}
```

**200: Success**

```json
{
  "mapsession_id": 1,
  "name": "Map_001",
  "methode": "SLAM",
  "width": 2,
  "height": 2,
  "ursprung": "x=-10.0, y=-10.0, theta=0.0",
  "karte": "_wAAZA==",
  "resolution": 0.05,
  "id": 1
}
```

### POST `/maps/`

The response does not contain the new `id`. `mapsession_id` is not checked for existence.

> **Known problem:** `karte` is not base64 decoded on upload. The response below therefore differs from the request, and the stored grid is wrong. Fix in `routers/Map.py`: `model_config = ConfigDict(ser_json_bytes="base64", val_json_bytes="base64")`

**Request**

```bash
curl -X POST http://127.0.0.1:8000/maps/ \
  -H "X-API-Key: your-key" \
  -H "Content-Type: application/json" \
  -d '{"mapsession_id": 1, "name": "Map_002", "methode": "SLAM", "width": 2, "height": 2, "ursprung": "x=-10.0, y=-10.0, theta=0.0", "karte": "/wAAZA==", "resolution": 0.05}'
```

**422: empty body, required fields missing**

```json
{
  "detail": [
    {
      "type": "missing",
      "loc": [
        "body",
        "mapsession_id"
      ],
      "msg": "Field required",
      "input": {}
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "name"
      ],
      "msg": "Field required",
      "input": {}
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "methode"
      ],
      "msg": "Field required",
      "input": {}
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "width"
      ],
      "msg": "Field required",
      "input": {}
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "height"
      ],
      "msg": "Field required",
      "input": {}
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "ursprung"
      ],
      "msg": "Field required",
      "input": {}
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "karte"
      ],
      "msg": "Field required",
      "input": {}
    },
    {
      "type": "missing",
      "loc": [
        "body",
        "resolution"
      ],
      "msg": "Field required",
      "input": {}
    }
  ]
}
```

**422: `mapsession_id` has the wrong type**

```json
{
  "detail": [
    {
      "type": "int_type",
      "loc": [
        "body",
        "mapsession_id"
      ],
      "msg": "Input should be a valid integer",
      "input": [
        1
      ]
    }
  ]
}
```

**200: Success**

```json
{
  "mapsession_id": 1,
  "name": "Map_002",
  "methode": "SLAM",
  "width": 2,
  "height": 2,
  "ursprung": "x=-10.0, y=-10.0, theta=0.0",
  "karte": "L3dBQVpBPT0=",
  "resolution": 0.05
}
```

## Deleting

Deleting a robot or session keeps the sessions and maps that belong to it.

### DELETE `/maps/{id}`

**Request**

```bash
curl -X DELETE http://127.0.0.1:8000/maps/1 \
  -H "X-API-Key: your-key"
```

**404: ID does not exist**

```json
{
  "detail": "Eintrag in'Map' mit ID '99'nicht gefunden."
}
```

**422: ID is not a number**

```json
{
  "detail": [
    {
      "type": "int_parsing",
      "loc": [
        "path",
        "id"
      ],
      "msg": "Input should be a valid integer, unable to parse string as an integer",
      "input": "abc"
    }
  ]
}
```

**200: Success**

```json
{
  "status_code": 200,
  "detail": "Map deleted successfully",
  "headers": null
}
```

### DELETE `/mapsession/{id}`

**Request**

```bash
curl -X DELETE http://127.0.0.1:8000/mapsession/1 \
  -H "X-API-Key: your-key"
```

**404: ID does not exist**

```json
{
  "detail": "Eintrag in'Mapsession' mit ID '99'nicht gefunden."
}
```

**422: ID is not a number**

```json
{
  "detail": [
    {
      "type": "int_parsing",
      "loc": [
        "path",
        "id"
      ],
      "msg": "Input should be a valid integer, unable to parse string as an integer",
      "input": "abc"
    }
  ]
}
```

**200: Success**

```json
{
  "status_code": 200,
  "detail": "Mapsession deleted successfully",
  "headers": null
}
```

### DELETE `/robots/{id}`

**Request**

```bash
curl -X DELETE http://127.0.0.1:8000/robots/1 \
  -H "X-API-Key: your-key"
```

**404: ID does not exist**

```json
{
  "detail": "Eintrag in'Robot' mit ID '99'nicht gefunden."
}
```

**422: ID is not a number**

```json
{
  "detail": [
    {
      "type": "int_parsing",
      "loc": [
        "path",
        "id"
      ],
      "msg": "Input should be a valid integer, unable to parse string as an integer",
      "input": "abc"
    }
  ]
}
```

**200: Success**

```json
{
  "status_code": 200,
  "detail": "Robot deleted successfully",
  "headers": null
}
```