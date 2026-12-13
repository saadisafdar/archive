.data
    result_msg: .asciiz "Sum = "
    newline:    .asciiz "\n"

.text
.globl main

main:
    li $t0, 0
    li $t1, 1
    li $t2, 5

loop:
    bgt $t1, $t2, end_loop

    sll $t3, $t1, 1
    add $t0, $t0, $t3

    addi $t1, $t1, 1
    j loop

end_loop:
    li $v0, 4
    la $a0, result_msg
    syscall

    li $v0, 1
    move $a0, $t0
    syscall

    li $v0, 4
    la $a0, newline
    syscall

    li $v0, 10
    syscall
