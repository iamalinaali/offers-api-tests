# Тест-кейсы

### Создание объявления

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>1</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявления с валидными данными</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Тело запроса:

```json
{
  "sellerID": 131806,
  "name": "книга",
  "price": 99,
  "statistics": {
    "likes": 88,
    "viewCount": 90,
    "contacts": 5
  }
}
```

   </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить POST-запрос на создание объявления с валидными данными на <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP <br/>
    3. Проверить тело ответа от сервера <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 200 OK <br/>
        2. В теле ответа возвращен уникальный идентификатор объявления:

```json
    {
        "status": "Сохранили объявление - 3f59de92-10ca-45d5-9eba-fe3bd55147c5"
    }
```

<br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>2</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявления с идентичными данными уже существующего объявления этого же продавца</td>
</tr>
<tr>
    <td>Pre-conditions</td>
    <td>Создано объявление с уникальным идентификатором</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Тело запроса:

```json
{
  "sellerID": 131806,
  "name": "книга",
  "price": 99,
  "statistics": {
    "likes": 88,
    "viewCount": 90,
    "contacts": 5
  }
}
```

   </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить POST-запрос на создание объявления с идентичными данными уже существующего объявления этого же продавца на <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP <br/>
    3. Проверить уникальность идентификатора объявления <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 200 OK <br/>
        2. В теле ответа возвращен уникальный идентификатор объявления, отличающийся от идентификаторов других объявлений этого же продавца:

```json
    {
        "status": "Сохранили объявление - 604bec2f-213c-4d12-b9ca-1ccb06bda301"
    }
```

<br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>3</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявления с невалидным значением идентификатора продавца</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Тело запроса:

```json
{
  "sellerID": <число меньше единицы или строка>,
  "name": "книга",
  "price": 99,
  "statistics": {
    "likes": 88,
    "viewCount": 90,
    "contacts": 5
  }
}
```

   </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить POST-запрос на создание объявления с невалидным значением идентификатора продавца на <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Объявление не создано <br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>4</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявления без идентификатора продавца</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Тело запроса:

```json
{
  "name": "книга",
  "price": 99,
  "statistics": {
    "likes": 88,
    "viewCount": 90,
    "contacts": 5
  }
}
```

   </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить POST-запрос на создание объявления без идентификатора продавца на <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Объявление не создано <br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>5</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявления с невалидным значением цены</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Тело запроса:

```json
{
  "sellerID": 131806,
  "name": "книга",
  "price": <отрицательное число или строка>,
  "statistics": {
    "likes": 88,
    "viewCount": 90,
    "contacts": 5
  }
}
```

   </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить POST-запрос на создание объявления с невалидным значением цены на <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Объявление не создано <br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>6</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявления без цены</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Тело запроса:

```json
{
  "sellerID": 131806,
  "name": "книга",
  "statistics": {
    "likes": 88,
    "viewCount": 90,
    "contacts": 5
  }
}
```

   </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить POST-запрос на создание объявления без цены <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Объявление не создано <br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>7</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявлений с невалидными значениями контактов, добавлений в избранное, количества просмотров</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Тело запроса:

```json
{
  "sellerID": 131806,
  "name": "книга",
  "price": 99,
  "statistics": {
    "likes": <отрицательное число или строка>,
    "viewCount": 90,
    "contacts": 5
  }
}
```
```json
{
  "sellerID": 131806,
  "name": "книга",
  "price": 99,
  "statistics": {
    "likes": 88,
    "viewCount": <отрицательное число или строка>,
    "contacts": 5
  }
}
```
```json
{
  "sellerID": 131806,
  "name": "книга",
  "price": 99,
  "statistics": {
    "likes": 88,
    "viewCount": 90,
    "contacts": <отрицательное число или строка>
  }
}
```

   </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. По отдельности для каждого параметра (контакты, добавления в избранное, просмотры) отправить POST-запрос на создание объявлений с невалидными значениями этих параметров на <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP для каждого созданного объявления <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Объявления не созданы <br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>8</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявлений без контактов, добавлений в избранное или количества просмотров</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Тело запроса:

```json
{
  "sellerID": 131806,
  "name": "книга",
  "price": 99,
  "statistics": {
    "viewCount": 90,
    "contacts": 5
  }
}
```
```json
{
  "sellerID": 131806,
  "name": "книга",
  "price": 99,
  "statistics": {
    "likes": 88,
    "contacts": 5
  }
}
```
```json
{
  "sellerID": 131806,
  "name": "книга",
  "price": 99,
  "statistics": {
    "likes": 88,
    "viewCount": 90
  }
}
```

   </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. По отдельности для каждого параметра (контакты, добавления в избранное, просмотры) отправить POST-запрос на создание объявлений без этих параметров на <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP для каждого созданного объявления <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Объявления не созданы <br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>9</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявления без статистики</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Тело запроса:

```json
{
  "sellerID": 131806,
  "name": "книга",
  "price": 99
}
```

   </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить POST-запрос на создание объявления без статистики на <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Объявление не создано <br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>10</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявления с невалидным значением названия</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Тело запроса: <br/>

```json
{
  "sellerID": 131806,
  "name": <пустая строка, строка только с пробелом или число>,
  "price": 99,
  "statistics": {
    "likes": 88,
    "viewCount": 90,
    "contacts": 5
  }
}
```

   </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить POST-запрос на создание объявления с пустым значением названия на <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Объявление не создано <br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>11</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявления без параметра названия</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Тело запроса: <br/>

```json
{
  "sellerID": 131806,
  "price": 99,
  "statistics": {
    "likes": 88,
    "viewCount": 90,
    "contacts": 5
  }
}
```

   </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить POST-запрос на создание объявления без параметра названия на <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Объявление не создано <br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>12</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявления без тела запроса</td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить POST-запрос на создание объявления без тела запроса на <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Объявление не создано <br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>13</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Создание объявления с пустым объектом в теле запроса</td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить POST-запрос на создание объявления с пустым объектом в теле запроса на <span style="color:grey">https://qa-internship.avito.com/api/1//item</span><br/>
    2. Проверить код состояния HTTP <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Объявление не создано <br/>
    </td>
</tr>
</tbody>
</table>

### Получение объявления по его идентификатору

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>14</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Получение объявления по валидному идентификатору</td>
</tr>
<tr>
    <td>Pre-conditions</td>
    <td>Создано объявление с уникальным идентификатором</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Идентификатор объявления: <span style="color:grey">3f59de92-10ca-45d5-9eba-fe3bd55147c5</span> </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить GET-запрос на получение объявления по его уникальному идентификатору на <span style="color:grey">https://qa-internship.avito.com/api/1/item/:id</span><br/>
    2. Проверить код состояния HTTP <br/>
    3. Проверить тело ответа от сервера <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
     <td>
        1. Код состояния HTTP 200 OK <br/>
        2. В теле ответа возвращено объявление, соответствующее уникальному идентификатору:

```json
[
    {
        "createdAt": "2025-12-27 00:55:56.076562 +0300 +0300",
        "id": "3f59de92-10ca-45d5-9eba-fe3bd55147c5",
        "name": "книга",
        "price": 99,
        "sellerId": 131806,
        "statistics": {
            "contacts": 5,
            "likes": 88,
            "viewCount": 90
        }
    }
]
```

<br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>15</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Получение объявления по несуществующему идентификатору UUID формата</td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить GET-запрос на получение объявления по несуществующему идентификатору UUID формата на <span style="color:grey">https://qa-internship.avito.com/api/1/item/:id</span><br/>
    2. Проверить код состояния HTTP <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
     <td>
        1. Код состояния HTTP 404 Not Found <br/>
        2. Объявление не найдено
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>16</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Получение объявления по несуществующему идентификатору не UUID формата</td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить GET-запрос на получение объявления по несуществующему идентификатору не UUID формата на <span style="color:grey">https://qa-internship.avito.com/api/1/item/:id</span><br/>
    2. Проверить код состояния HTTP <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
     <td>
        1. Код состояния HTTP 400 Bad Request 
    </td>
</tr>
</tbody>
</table>

### Получение всех объявлений продавца по его идентификатору

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>17</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Получение всех объявлений продавца по его валидному идентификатору</td>
</tr>
<tr>
    <td>Pre-conditions</td>
    <td>Созданы одно или несколько объявлений продавца с уникальными идентификаторами</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Идентификатор продавца: <span style="color:grey">131806</span></td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить GET-запрос на получение объявлений продавца по его идентификатору на <span style="color:grey">https://qa-internship.avito.com/api/1/:sellerID/item</span><br/>
    2. Проверить код состояния HTTP <br/>
    3. Проверить тело ответа от сервера <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 200 OK <br/>
        2. В теле ответа возвращены все объявления, соответствующие уникальному идентификатору продавца:

```json
[
    {
        "createdAt": "2025-12-27 00:55:56.076562 +0300 +0300",
        "id": "3f59de92-10ca-45d5-9eba-fe3bd55147c5",
        "name": "книга",
        "price": 99,
        "sellerId": 131806,
        "statistics": {
            "contacts": 5,
            "likes": 88,
            "viewCount": 90
        }
    },
    ...
]
```

<br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>18</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Получение всех объявлений продавца по несуществующему идентификатору продавца</td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить GET-запрос на получение всех объявлений по несуществующему идентификатору продавца на <span style="color:grey">https://qa-internship.avito.com/api/1/:sellerID/item</span><br/>
    2. Проверить код состояния HTTP и тело ответа <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 404 Not Found <br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>19</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Получение всех объявлений продавца по невалидному идентификатору продавца</td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить GET-запрос на получение всех объявлений по невалидному идентификатору продавца на <span style="color:grey">https://qa-internship.avito.com/api/1/:sellerID/item</span><br/>
    2. Проверить код состояния HTTP и тело ответа <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. В теле ответа:

```json
{
    "result": {
        "message": "передан некорректный идентификатор продавца",
        "messages": {}
    },
    "status": "400"
}
```

<br/>
    </td>
</tr>
</tbody>
</table>

### Получение статистики объявления по его идентификатору 

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>20</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Получение статистики объявления по валидному идентификатору</td>
</tr>
<tr>
    <td>Pre-conditions</td>
    <td>Создано объявление с уникальным идентификатором</td>
</tr>
<tr>
    <td>Test data</td>
    <td>Идентификатор объявления: <span style="color:grey">3f59de92-10ca-45d5-9eba-fe3bd55147c5</span> </td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить GET-запрос на получение статистики объявления по его уникальному идентификатору на <span style="color:grey">https://qa-internship.avito.com/api/1/statistic/:id</span><br/>
    2. Проверить код состояния HTTP <br/>
    3. Проверить тело ответа от сервера <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
     <td>
        1. Код состояния HTTP 200 OK <br/>
        2. В теле ответа возвращена статистика объявления, соответствующего уникальному идентификатору:

```json
[
    {
        "contacts": 5,
        "likes": 88,
        "viewCount": 90
    }
]
```

<br/>
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>21</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Получение статистики объявления по несуществующему идентификатору UUID формата</td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить GET-запрос на получение статистики объявления по несуществующему идентификатору UUID формата на <span style="color:grey">https://qa-internship.avito.com/api/1/statistic/:id</span><br/>
    2. Проверить код состояния HTTP <br/>
    3. Проверить тело ответа от сервера <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 404 Not Found <br/>
        2. Объявление не найдено 
    </td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>22</td>
</tr>
<tr>
    <td>Summary</td>
    <td>Получение статистики объявления по несуществующему идентификатору не UUID формата</td>
</tr>
<tr>
    <td>Steps</td>
    <td>
    1. Отправить GET-запрос на получение статистики объявления по несуществующему идентификатору не UUID формата на <span style="color:grey">https://qa-internship.avito.com/api/1/statistic/:id</span><br/>
    2. Проверить код состояния HTTP <br/>
    3. Проверить тело ответа от сервера <br/>
    </td>
</tr>
<tr>
    <td>Expected results</td>
    <td>
        1. Код состояния HTTP 400 Bad Request
    </td>
</tr>
</tbody>
</table>