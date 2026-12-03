# TYPES OF PROGRAMMING
**Imperative** programming is a software paradigm where you write step-by-step commands that explicitly tell a computer how to perform a task and change program state

**Functional programming** is a declarative programming paradigm that builds software by applying and composing functions rather than changing program state or mutating data

**Object-oriented programming (OOP)** is a programming paradigm that organizes software around objects containing data (attributes) and behavior (methods).

you can find the example for all of this in `example.py`. 

## VIDEO

[![OOP Tutorial](https://img.youtube.com/vi/k4z8P8MCKgw/0.jpg)](https://www.youtube.com/watch?v=k4z8P8MCKgw)



## What Is Special About OOPS? 
1. Makes Your Code More Usable. 
2. Easier to work with larger programs.
3. OOP program prevent you from repeating code.
4. OOP provide you security.

## What are Classes?
A Car Is a Blueprint For Creating Objects.

**Example** : **MUSIC PRODUCTION**

1. In music production we want beat, vocals , mix mastering to make a song. 
2. so take the whole music production as a class.
3. we feed inputs to the class.
4. Then Our Song is READY.

in conclusion you need a blueprint for class.

## What are objects?
In Short, Objects Are The Instances of Class.

**using previous example** - our vocals, beat , mix mastering are the objects.

## What is Encapsulation?
**encapsulation** is about keeping some information(data) safe and only accessible in some specific ways. 

**Example** - You go to bank to take some loan. if your cibil score or credit score is not good you wouldn't be allowed to take loan from the bank but if your cibil score is good your then allowed to take loan.

**in conclusion** - keeping the data safe in the environment.


## What is Polymorphism?
**Polymorphism** means having many forms.

Example : A Video Editing Software Can Produce Many Types Of Videos Like Motion Graphics, Kinetic Typography etc. 

**polymorphism** basically is being able to show qualities or abilities of more than one or two things.


## What is inheritance? 
When one class inherits some feature from other class this phenomena is known as **Inheritance**.

**Example** : How You Inherit Genes of your parents.


## What is Abstraction?
when we only see the essential part of our code and hide the rest is the process of **abstraction.**

**Car Driving:** You only use the steering wheel, pedals, and gear stick to drive. The complex engine combustion, fuel injection, and braking hydraulics stay hidden under the hood.

## What Is `__init__()`?
`__init__()` is a special method that automatically executes when an object is created. It is commonly used to initialize object attributes.

## Attributes vs Methods
- Attributes: Variables that store information about an object.
- Methods: Functions defined inside a class that describe its behaviour.

```class Fighter:
    def __init__(self, name, age):
        self.name = name  # Attribute
        self.age = age    # Attribute

    def fight(self):      # Method
        print("Fighter is fighting!")
```

## What Is self?
self represents the current instance of a class.

It allows an object to access its own attributes and methods.

```class Fighter:
    def introduce(self):
        print("I am a UFC fighter!")
```

## Types of Inheritance
Briefly introduce these five types:
1. Single Inheritance
2. Multiple Inheritance
3. Multilevel Inheritance
4. Hierarchical Inheritance
5. Hybrid Inheritance

## Method Overriding
When a child class provides its own implementation of a method inherited from its parent class, it is called method overriding.

This is particularly important for understanding polymorphism.


## `UFC PROJECT`
There is a directory called `ufc_project` it's a project where you can create your fighters and make them fight. It uses oops **:)**