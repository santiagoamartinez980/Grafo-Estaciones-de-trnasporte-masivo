.MODEL SMALL
.STACK
.DATA
    num1 DB 0 ; entrada primer dato
    num2 DB 0 ; entrada segund dato
    num3 DB 0 ; resultado
    Msg1 DB 10,13 'Primer numero:$'
    Msg2 DB 10,13 'Segundo numero:$'
    Msg3 DB 10,13 'La suma es:$'
.CODE
MAIN:
    mov ax, @DATA
    mov ds, ax 

    mov ah, 9
    lea dx, Msg1
    int 21h
    mov ah,1; servicio de entrada
    int 21h
    sub al,30h 
    mov num1,al
    mov ah, 9
    lea dx, Msg2
    int 21h
    mov ah,1; servicio de entrada
    int 21h
    sub al,30h
    mov num2,al

    mov al,num1
    add al,num2
    add al,30h
    mov num3,al

    mov ah, 9
    lea dx, Msg3
    int 21h
    mov ah,2
    moc d1, num3
    int 21h

    moov ah,4ch; terminar programa
    int 21h
END MAIN

