# Баг-репорты

<table>
<tbody>
<tr>
    <td>ID</td>
    <td>1</td>
</tr>
<tr>
    <td>Summary</td>
    <td>
        Сохраняется объявление с отрицательным значением идентификатора продавца
    </td>
</tr>
<tr>
    <td>Expected result</td>
    <td>
        1. Вывод кода состояния HTTP 400 Bad Request <br/>
        2. Отсутствие возможности сохранить объявление
    </td>
</tr>
<tr>
    <td>Actual result</td>
    <td>
        1. Объявление со значением "sellerId" < 0 сохранено <br/>
        2. Код состояния HTTP 200 OK <br/>
        3. При запросе объявлений продавца с отрицательным id успешно выводится список его объявлений 
    </td>
</tr>
<tr>
    <td>Priority</td>
    <td>
        P1 High
    </td>
</tr>
<tr>
    <td>Steps to reproduce</td>
    <td>
        1. Присвоить параметру "sellerId" значение меньше нуля <br/>
        2. Сохранить объявление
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
    <td>
        Сохраняется объявление с отрицательным значением цены
    </td>
</tr>
<tr>
    <td>Expected result</td>
    <td>
        1. Вывод кода состояния HTTP 400 Bad Request<br/>
        2. Отсутствие возможности сохранить объявление
    </td>
</tr>
<tr>
    <td>Actual result</td>
    <td>
        1. Объявление со значением "price" < 0 сохранено <br/>
        2. Код состояния HTTP 200 OK
    </td>
</tr>
<tr>
    <td>Priority</td>
    <td>
        P1 High
    </td>
</tr>
<tr>
    <td>Steps to reproduce</td>
    <td>
        1. Присвоить параметру "price" значение меньше нуля <br/>
        2. Сохранить объявление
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
    <td>
        Сохраняется объявление с названием, состоящим только из пробела(-ов)
    </td>
</tr>
<tr>
    <td>Expected result</td>
    <td>
        1. Вывод кода состояния HTTP 400 Bad Request при создании объявления с названием, состоящим только из пробела(-ов) <br/>
        2. Отсутствие возможности сохранить объявление
    </td>
</tr>
<tr>
    <td>Actual result</td>
    <td>
        1. Объявление сохранено <br/>
        2. Код состояния HTTP 200 OK <br/>
    </td>
</tr>
<tr>
    <td>Priority</td>
    <td>
        P1 High
    </td>
</tr>
<tr>
    <td>Steps to reproduce</td>
    <td>
        1. Присвоить параметру "name" значение, состоящее только из пробела(-ов) <br/>
        2. Сохранить объявление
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
    <td>
        Сохраняются объявления с отрицательными значениями контактов, добавлений в избранное, количества просмотров
    </td>
</tr>
<tr>
    <td>Expected result</td>
    <td>
        1. Вывод кода состояния HTTP 400 Bad Request <br/>
        2. Отсутствие возможности сохранить объявление
    </td>
</tr>
<tr>
    <td>Actual result</td>
    <td>
        1. Объявления с отрицательными значениями "contacts", "likes", "viewCount" сохранены <br/>
        2. Код состояния HTTP 200 OK
    </td>
</tr>
<tr>
    <td>Priority</td>
    <td>
        P1 High
    </td>
</tr>
<tr>
    <td>Steps to reproduce</td>
    <td>
        1. Присвоить отрицательные значения параметрам "contacts", "likes" и "viewCount" (отдельно или всем сразу)<br/>
        2. Сохранить объявление 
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
    <td>
        Некорректное сообщение в теле ответа при создании объявления без статистики
    </td>
</tr>
<tr>
    <td>Expected result</td>
    <td>
        1. Вывод кода состояния HTTP 400 Bad Request <br/>
        2. Отсутствие возможности сохранить объявление <br/>
        3. В теле ответа:

```json
{
    "result": {
        "message": "поле statistics обязательно",
        "messages": {}
    },
    "status": "400"
}
```

</tr>
<tr>
    <td>Actual result</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Отсутствие возможности сохранить объявление <br/>
        3. В теле ответа:

```json
{
    "result": {
        "message": "поле likes обязательно",
        "messages": {}
    },
    "status": "400"
}
```

</tr>
<tr>
    <td>Priority</td>
    <td>
        P3 Low
    </td>
</tr>
<tr>
    <td>Steps to reproduce</td>
    <td>
        1. Сохранить объявление без параметра "statistics"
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
    <td>
        Некорректное сообщение в теле ответа при создании объявления с пустым объектом
    </td>
</tr>
<tr>
    <td>Expected result</td>
    <td>
        1. Вывод кода состояния HTTP 400 Bad Request <br/>
        2. Отсутствие возможности сохранить объявление <br/>
        3. В теле ответа:

```json
{
    "result": {
        "message": "отсутствуют обязательные поля",
        "messages": {}
    },
    "status": "400"
}
```

</tr>
<tr>
    <td>Actual result</td>
    <td>
        1. Код состояния HTTP 400 Bad Request <br/>
        2. Отсутствие возможности сохранить объявление <br/>
        3. В теле ответа:

```json
{
    "result": {
        "message": "поле name обязательно",
        "messages": {}
    },
    "status": "400"
}
```

</tr>
<tr>
    <td>Priority</td>
    <td>
        P3 Low
    </td>
</tr>
<tr>
    <td>Steps to reproduce</td>
    <td>
        1. Сохранить объявление с пустым телом запроса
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
    <td>
        Неверный код состояния HTTP при получении всех объявлений продавца по несуществующему идентификатору продавца
    </td>
</tr>
<tr>
    <td>Expected result</td>
    <td>
        1. Вывод кода состояния HTTP 404 Not Found <br/>
    </td>
</tr>
<tr>
    <td>Actual result</td>
    <td>
        1. Вывод кода состояния HTTP 200 OK
        2. В теле ответа пустой массив
    </td>
</tr>
<tr>
    <td>Priority</td>
    <td>
        P2 Medium
    </td>
</tr>
<tr>
    <td>Steps to reproduce</td>
    <td>
        1. Присвоить отрицательные значения параметрам "contacts", "likes" и "viewCount" (отдельно или всем сразу)<br/>
        2. Сохранить объявление 
    </td>
</tr>
</tbody>
</table>