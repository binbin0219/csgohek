import customtkinter as ctk
from gui.theme import (
    FONT_TITLE, FONT_SUBTITLE, FONT_SECTION_TITLE, FONT_SECTION_DESCRIPTION,
    FONT_ITEM_LABEL, FONT_ITEM_DESCRIPTION,
    COLOR_TEXT_PRIMARY, COLOR_TEXT_SECONDARY,
    SECTION_STYLE, SETTING_ITEM_STYLE, ENTRY_STYLE, SLIDER_STYLE
)

def populate_additional_settings(main_window, frame):
    """填充附加设置页面（Bunnyhop 和 NoFlash）"""
    settings = ctk.CTkScrollableFrame(
        frame,
        fg_color="transparent"
    )
    settings.pack(fill="both", expand=True, padx=40, pady=40)
    
    settings._parent_canvas.configure(yscrollincrement=5)
    
    title_frame = ctk.CTkFrame(settings, fg_color="transparent")
    title_frame.pack(fill="x", pady=(0, 40))
    
    title_label = ctk.CTkLabel(
        title_frame,
        text="⚡ 附加设置",
        font=FONT_TITLE,
        text_color=COLOR_TEXT_PRIMARY,
        anchor="w"
    )
    title_label.pack(side="left")
    
    subtitle_label = ctk.CTkLabel(
        title_frame,
        text="配置自动连跳和防闪光偏好",
        font=FONT_SUBTITLE,
        text_color=COLOR_TEXT_SECONDARY,
        anchor="w"
    )
    subtitle_label.pack(side="left", padx=(20, 0), pady=(10, 0))
    
    create_bunnyhop_config_section(main_window, settings)
    create_noflash_config_section(main_window, settings)

def create_bunnyhop_config_section(main_window, parent):
    """创建自动连跳配置区"""
    section = ctk.CTkFrame(parent, **SECTION_STYLE)
    section.pack(fill="x", pady=(0, 30))
    
    header = ctk.CTkFrame(section, fg_color="transparent")
    header.pack(fill="x", padx=40, pady=(40, 30))
    
    ctk.CTkLabel(
        header,
        text="🐰 自动连跳配置",
        font=FONT_SECTION_TITLE,
        text_color=COLOR_TEXT_PRIMARY,
        anchor="w"
    ).pack(side="left")
    
    ctk.CTkLabel(
        header,
        text="控制自动连跳行为",
        font=FONT_SECTION_DESCRIPTION,
        text_color=COLOR_TEXT_SECONDARY,
        anchor="e"
    ).pack(side="right")
    
    settings_list = [
        ("跳跃按键", "entry", "JumpKey", "触发自动连跳的按键（例如：空格或鼠标4）"),
        ("跳跃延迟", "entry", "JumpDelay", "跳跃间隔时间（秒，0.01-0.5）")
    ]
    
    for i, (label_text, widget_type, key, description) in enumerate(settings_list):
        create_setting_item(section, label_text, description, widget_type, key, main_window, is_last=(i == len(settings_list) - 1))

def create_noflash_config_section(main_window, parent):
    """创建防闪光配置区"""
    section = ctk.CTkFrame(parent, **SECTION_STYLE)
    section.pack(fill="x", pady=(0, 30))
    
    header = ctk.CTkFrame(section, fg_color="transparent")
    header.pack(fill="x", padx=40, pady=(40, 30))
    
    ctk.CTkLabel(
        header,
        text="🌞 防闪光配置",
        font=FONT_SECTION_TITLE,
        text_color=COLOR_TEXT_PRIMARY,
        anchor="w"
    ).pack(side="left")
    
    ctk.CTkLabel(
        header,
        text="控制闪光抑制强度",
        font=FONT_SECTION_DESCRIPTION,
        text_color=COLOR_TEXT_SECONDARY,
        anchor="e"
    ).pack(side="right")
    
    settings_list = [
        ("闪光抑制强度", "slider", "FlashSuppressionStrength", "闪光抑制强度（0.0-100.0）")
    ]
    
    for i, (label_text, widget_type, key, description) in enumerate(settings_list):
        create_setting_item(section, label_text, description, widget_type, key, main_window, is_last=(i == len(settings_list) - 1))

def create_setting_item(parent, label_text, description, widget_type, key, main_window, is_last=False):
    """创建单个设置项"""
    item_frame = ctk.CTkFrame(parent, fg_color="transparent")
    item_frame.pack(fill="x", padx=40, pady=(0, 30 if not is_last else 40))
    
    container = ctk.CTkFrame(item_frame, **SETTING_ITEM_STYLE)
    container.pack(fill="x")
    
    content_frame = ctk.CTkFrame(container, fg_color="transparent")
    content_frame.pack(fill="x", padx=25, pady=25)
    
    label_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
    label_frame.pack(side="left", fill="x", expand=True)
    
    ctk.CTkLabel(
        label_frame,
        text=label_text,
        font=FONT_ITEM_LABEL,
        text_color=COLOR_TEXT_PRIMARY,
        anchor="w"
    ).pack(fill="x", pady=(0, 4))
    
    ctk.CTkLabel(
        label_frame,
        text=description,
        font=FONT_ITEM_DESCRIPTION,
        text_color=COLOR_TEXT_SECONDARY,
        anchor="w",
        wraplength=400
    ).pack(fill="x")
    
    widget_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
    widget_frame.pack(side="right", padx=(30, 0))
    
    if widget_type == "entry":
        widget = ctk.CTkEntry(widget_frame, justify="center", **ENTRY_STYLE)
        if key == "JumpKey":
            main_window.jump_key_entry = widget
            widget.insert(0, main_window.bunnyhop.config.get('Bunnyhop', {}).get('JumpKey', 'space'))
        elif key == "JumpDelay":
            main_window.jump_delay_entry = widget
            widget.insert(0, str(main_window.bunnyhop.config.get('Bunnyhop', {}).get('JumpDelay', 0.01)))
        widget.bind("<FocusOut>", lambda e: main_window.save_settings())
        widget.bind("<Return>", lambda e: main_window.save_settings())
        widget.pack()
    
    elif widget_type == "slider":
        slider_container = ctk.CTkFrame(widget_frame, fg_color="transparent")
        slider_container.pack()
        
        value_frame = ctk.CTkFrame(slider_container, corner_radius=8, fg_color=("#e2e8f0", "#374151"), width=60, height=35)
        value_frame.pack(side="right", padx=(15, 0))
        value_frame.pack_propagate(False)
        
        value_label = ctk.CTkLabel(
            value_frame,
            text=f"{main_window.noflash.config['NoFlash'].get(key, 0.0):.1f}",
            font=FONT_ITEM_LABEL,
            text_color=COLOR_TEXT_PRIMARY
        )
        value_label.pack(expand=True)
        
        widget = ctk.CTkSlider(
            slider_container,
            from_=0.0,
            to=100.0,
            number_of_steps=1000,
            command=lambda e: update_slider_value(e, key, main_window),
            **SLIDER_STYLE
        )
        widget.set(main_window.noflash.config["NoFlash"].get(key, 0.0))
        widget.pack(side="left")
        
        widget.value_label = value_label
        main_window.__setattr__(f"{key}_slider", widget)
        main_window.__setattr__(f"{key}_value_label", value_label)

    return item_frame

def update_slider_value(event, key, main_window):
    """更新滑块值显示并保存设置"""
    value = main_window.__getattribute__(f"{key}_slider").get()
    main_window.__getattribute__(f"{key}_slider").value_label.configure(text=f"{value:.1f}")
    main_window.save_settings(show_message=False)
