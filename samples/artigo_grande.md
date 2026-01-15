# Artigo sobre Desenvolvimento Web Moderno

<!-- TOC -->

## Introducao

O desenvolvimento web passou por transformacoes significativas nas ultimas decadas. Desde as primeiras paginas estaticas ate as aplicacoes web complexas de hoje, a evolucao foi enorme. Este artigo explora as principais tecnologias, frameworks e praticas que definem o desenvolvimento web moderno.

## Fundamentos do frontend

### HTML5 e semantica

HTML5 introduziu elementos semanticos que melhoram a acessibilidade e o SEO. Tags como `<header>`, `<nav>`, `<main>`, `<article>`, `<section>`, `<aside>` e `<footer>` permitem estruturar o conteudo de forma mais significativa.

```html
<article>
    <header>
        <h1>Titulo do Artigo</h1>
        <p>Publicado em <time datetime="2026-01-15">15/01/2026</time></p>
    </header>
    <section>
        <h2>Introducao</h2>
        <p>Conteudo da introducao...</p>
    </section>
</article>
```

### CSS moderno

#### Flexbox

Flexbox revolucionou a forma como criamos layouts. Com propriedades como `display: flex`, `justify-content` e `align-items`, criar layouts responsivos ficou muito mais simples.

```css
.container {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
}

.item {
    flex: 1 1 300px;
}
```

#### CSS Grid

Grid e ainda mais poderoso para layouts bidimensionais. Permite controlar linhas e colunas simultaneamente.

```css
.grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 24px;
}
```

#### Variaveis CSS

Variaveis CSS (custom properties) permitem temas e consistencia.

```css
:root {
    --primary: #4a90d9;
    --spacing: 16px;
}
```

### JavaScript moderno

#### ES6+

O ECMAScript 2015 (ES6) trouxe recursos que mudaram a forma como escrevemos JavaScript: arrow functions, classes, template literals, destructuring, spread operator, modules e muito mais.

```javascript
const usuarios = [
    { nome: 'Alice', idade: 28 },
    { nome: 'Bob', idade: 35 },
];

const nomes = usuarios
    .filter(u => u.idade > 30)
    .map(u => u.nome);
```

#### Assincronicidade

Async/await simplificou o trabalho com operacoes assincronas.

```javascript
async function carregarDados() {
    try {
        const response = await fetch('/api/dados');
        const dados = await response.json();
        return dados;
    } catch (error) {
        console.error('Erro:', error);
    }
}
```

### Frameworks frontend

#### React

React, mantido pelo Meta, e uma biblioteca para construir interfaces de usuario com componentes reutilizaveis. Seu virtual DOM e o modelo de componentes baseados em estado tornaram o React uma escolha popular.

Vantagens do React:
- Componentizacao
- Ecossistema rico (Next.js, React Router, Redux)
- React Native para mobile
- Grande comunidade

#### Vue.js

Vue.js e um framework progressivo que ganhou popularidade por sua curva de aprendizado suave e flexibilidade.

```javascript
// Componente Vue 3
const app = Vue.createApp({
    data() {
        return {
            mensagem: 'Ola Vue!'
        }
    }
})
```

#### Angular

Angular e um framework completo mantido pelo Google, com ferramentas integradas para roteamento, formularios, HTTP client e mais.

## Desenvolvimento backend

### Node.js e Express

Node.js permitiu que JavaScript fosse usado no servidor. Express e o framework web mais popular do ecossistema Node.

```javascript
const express = require('express');
const app = express();

app.get('/api/usuarios', async (req, res) => {
    const usuarios = await db.findMany();
    res.json(usuarios);
});
```

### Python e Django

Django e um framework Python full-stack que segue o padrao "batteries included". Inclui ORM, admin panel, autenticacao e muito mais.

```python
# Django views
from django.http import JsonResponse
from .models import Usuario

def listar_usuarios(request):
    usuarios = Usuario.objects.filter(ativo=True)
    data = [{'id': u.id, 'nome': u.nome} for u in usuarios]
    return JsonResponse(data, safe=False)
```

### FastAPI

FastAPI e um framework moderno para APIs com Python, com suporte nativo a async/await, OpenAPI e validacao com Pydantic.

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Usuario(BaseModel):
    nome: str
    email: str

@app.post("/usuarios")
async def criar_usuario(usuario: Usuario):
    return {"id": 1, **usuario.dict()}
```

## Bancos de dados

### Relacionais

PostgreSQL e MySQL continuam sendo escolhas solidas para dados relacionais. PostgreSQL se destaca por recursos avancados como JSONB, indices GIN e extensoes como PostGIS.

```sql
CREATE INDEX idx_usuarios_email ON usuarios(email);

SELECT u.nome, COUNT(p.id) as total_pedidos
FROM usuarios u
LEFT JOIN pedidos p ON u.id = p.usuario_id
GROUP BY u.id, u.nome
HAVING COUNT(p.id) > 5;
```

### NoSQL

MongoDB, Redis e Cassandra atendem casos de uso especificos onde modelos relacionais nao sao ideais.

### ORMs

Object-Relational Mapping (ORM) como Prisma, TypeORM, SQLAlchemy, Django ORM e Sequelize abstraem a complexidade do SQL.

## DevOps e deploy

### Containers com Docker

Docker simplifica o empacotamento e deploy de aplicacoes.

```dockerfile
FROM node:20-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["npm", "start"]
```

### CI/CD

Integracao continua e deploy continuo sao praticas essenciais. GitHub Actions, GitLab CI e Jenkins sao ferramentas populares.

```yaml
# GitHub Actions example
name: Test and Deploy
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm ci
      - run: npm test
```

## Performance web

### Core Web Vitals

Google define metricas essenciais de performance: LCP (carregamento), FID/INP (interatividade), CLS (estabilidade visual).

### Otimizacao de assets

- Compressao de imagens (WebP, AVIF)
- Code splitting e lazy loading
- Tree shaking
- Minificacao de CSS/JS

### Cache e CDN

Estrategias de cache no browser, CDN (Cloudflare, CloudFront) e cache de API melhoram drasticamente a performance.

## Seguranca web

### OWASP Top 10

As principais vulnerabilidades web segundo OWASP:
1. Broken Access Control
2. Cryptographic Failures
3. Injection (SQL, XSS)
4. Insecure Design
5. Security Misconfiguration

### Autenticacao e autorizacao

JWT (JSON Web Tokens), OAuth 2.0 e session-based auth sao as principais abordagens.

```javascript
// JWT verification middleware
function authenticateToken(req, res, next) {
    const token = req.headers['authorization']?.split(' ')[1];
    if (!token) return res.sendStatus(401);
    
    jwt.verify(token, process.env.JWT_SECRET, (err, user) => {
        if (err) return res.sendStatus(403);
        req.user = user;
        next();
    });
}
```

## Testes

### Testes unitarios

Jest, Vitest e Mocha sao frameworks populares.

```javascript
test('deve somar dois numeros', () => {
    expect(soma(2, 3)).toBe(5);
});
```

### Testes de integracao

Testam a interacao entre diferentes partes do sistema.

### E2E

Cypress e Playwright permitem testar fluxos completos no browser.

## Conclusao

O desenvolvimento web moderno exige conhecimento em diversas areas: frontend, backend, banco de dados, devops, seguranca e performance. A boa noticia e que o ecossistema de ferramentas e frameworks esta mais maduro do que nunca, permitindo que desenvolvedores criem aplicacoes robustas e escalaveis com produtividade cada vez maior.

A chave e focar nos fundamentos, escolher as ferramentas certas para cada projeto e nunca parar de aprender. A web continua evoluindo, e acompanhar essa evolucao e parte da jornada de todo desenvolvedor.

## Referencias

- MDN Web Docs
- State of JS 2025 Survey
- Web.dev by Google
- OWASP Top 10