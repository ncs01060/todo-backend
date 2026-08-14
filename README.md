# todo

FastAPI 기반 할 일 관리 API

## 실행 방법

### 1. 가상환경 활성화

```bash
source myenv/bin/activate
```

### 2. 의존성 설치

```bash
pip install -r requirements.txt
```

### 3. 개발 서버 실행

```bash
fastapi dev main.py
```

실행 후 `http://127.0.0.1:8000` 에서 접속 가능하며, `http://127.0.0.1:8000/docs` 에서 API 문서를 확인할 수 있습니다.

## API

| Method | Path | 설명 |
| --- | --- | --- |
| GET | `/` | 헬스 체크 |
| GET | `/getTodo` | 전체 할 일 목록 조회 |
| POST | `/upload` | 할 일 추가 |
| POST | `/update` | 할 일 수정 |
| POST | `/delete` | 할 일 삭제 |
